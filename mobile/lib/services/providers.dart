import 'dart:async';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:supabase_flutter/supabase_flutter.dart';
import '../core/constants/app_config.dart';
import '../core/l10n/app_strings.dart';
import 'supabase_service.dart';
import 'live_model_results.dart';
import '../features/market/models/market_price.dart';
import '../features/prediction/models/price_prediction.dart';
import '../features/alerts/models/crop_alert.dart';
import '../features/chat/models/chat_models.dart';

// ── Language / Localisation ───────────────────────────────────────────────────
final appLangProvider = StateProvider<String>((ref) => 'en');
final appStringsProvider = Provider<AppStrings>(
  (ref) => AppStrings(ref.watch(appLangProvider)),
);

// Single API provider — fetches live Supabase and model-service results.
final apiProvider = Provider((ref) => ApiService());

// Refresh data-backed screens shortly after a cloud sync changes market_prices.
// A trailing debounce coalesces the many row events from one bulk sync.
final marketPricesRealtimeProvider = StreamProvider.autoDispose<int>((ref) {
  if (!AppConfig.isSupabaseConfigured || AppConfig.isAuthMock) {
    return const Stream<int>.empty();
  }

  final events = StreamController<int>();
  var revision = 0;
  Timer? debounce;
  final recoveryRefresh = Timer.periodic(const Duration(minutes: 15), (_) {
    if (!events.isClosed) events.add(++revision);
  });
  final channel = Supabase.instance.client
      .channel('market-prices-refresh')
      .onPostgresChanges(
        event: PostgresChangeEvent.all,
        schema: 'public',
        table: 'market_prices',
        callback: (_) {
          debounce?.cancel();
          debounce = Timer(const Duration(seconds: 10), () {
            if (!events.isClosed) events.add(++revision);
          });
        },
      )
      .subscribe();

  ref.onDispose(() {
    debounce?.cancel();
    recoveryRefresh.cancel();
    unawaited(channel.unsubscribe().then<void>((_) {}));
    unawaited(events.close());
  });
  return events.stream;
});

final chatRoomsRealtimeProvider = StreamProvider.autoDispose<int>((ref) {
  if (!AppConfig.isSupabaseConfigured || AppConfig.isAuthMock) {
    return const Stream<int>.empty();
  }

  final events = StreamController<int>();
  var revision = 0;
  Timer? debounce;
  final channel = Supabase.instance.client
      .channel('chat-rooms-refresh')
      .onPostgresChanges(
        event: PostgresChangeEvent.all,
        schema: 'public',
        table: 'chat_rooms',
        callback: (_) {
          debounce?.cancel();
          debounce = Timer(const Duration(milliseconds: 500), () {
            if (!events.isClosed) events.add(++revision);
          });
        },
      )
      .subscribe();

  ref.onDispose(() {
    debounce?.cancel();
    unawaited(channel.unsubscribe().then<void>((_) {}));
    unawaited(events.close());
  });
  return events.stream;
});

final alertsRealtimeProvider = StreamProvider.autoDispose<int>((ref) {
  if (!AppConfig.isSupabaseConfigured || AppConfig.isAuthMock) {
    return const Stream<int>.empty();
  }
  final userId = Supabase.instance.client.auth.currentUser?.id;
  if (userId == null) return const Stream<int>.empty();

  final events = StreamController<int>();
  var revision = 0;
  Timer? debounce;
  final channel = Supabase.instance.client
      .channel('alerts-refresh-$userId')
      .onPostgresChanges(
        event: PostgresChangeEvent.all,
        schema: 'public',
        table: 'alerts',
        filter: PostgresChangeFilter(
          type: PostgresChangeFilterType.eq,
          column: 'farmer_id',
          value: userId,
        ),
        callback: (_) {
          debounce?.cancel();
          debounce = Timer(const Duration(milliseconds: 500), () {
            if (!events.isClosed) events.add(++revision);
          });
        },
      )
      .subscribe();

  ref.onDispose(() {
    debounce?.cancel();
    unawaited(channel.unsubscribe().then<void>((_) {}));
    unawaited(events.close());
  });
  return events.stream;
});

// ── Market ────────────────────────────────────────────────────────────────────

final marketFilterProvider = StateProvider((ref) => MarketFilter());

class MarketFilter {
  final String state;
  final String commodity;
  final String? district;
  MarketFilter({
    this.state = 'All States',
    this.commodity = 'All',
    this.district,
  });
  MarketFilter copyWith({
    String? state,
    String? commodity,
    String? district,
    bool clearDistrict = false,
  }) => MarketFilter(
    state: state ?? this.state,
    commodity: commodity ?? this.commodity,
    district: clearDistrict ? null : district ?? this.district,
  );
}

final marketPricesProvider = FutureProvider.autoDispose<List<MarketPrice>>((
  ref,
) {
  ref.watch(marketPricesRealtimeProvider);
  final filter = ref.watch(marketFilterProvider);
  return ref
      .read(apiProvider)
      .fetchMarketPrices(
        state: filter.state,
        commodity: filter.commodity,
        district: filter.district,
        limit: 30,
      );
});

// States already synced with the live Agmarknet feed this session — avoids re-syncing on every rebuild.
final syncedStatesProvider = StateProvider<Set<String>>((ref) => {});
// Timestamp of the last successful source fetch, kept per selected market filter.
final marketSyncTimesProvider = StateProvider<Map<String, DateTime>>(
  (ref) => {},
);

// The signed-in farmer's home district, used to prioritize their local market.
final userDistrictProvider = StateProvider<String>((ref) => '');

class PriceHistory {
  final List<MapEntry<DateTime, double>> points;
  const PriceHistory(this.points);

  List<double> get values => points.map((point) => point.value).toList();
}

final priceHistoryProvider = FutureProvider.autoDispose
    .family<PriceHistory, String>((ref, commodity) async {
      ref.watch(marketPricesRealtimeProvider);
      final observations = await ref
          .read(apiProvider)
          .fetchPriceHistory(commodity);
      return PriceHistory(observations);
    });

// All current market prices, unfiltered — used by the Analytics dashboard.
final analyticsMarketPricesProvider =
    FutureProvider.autoDispose<List<MarketPrice>>((ref) {
      ref.watch(marketPricesRealtimeProvider);
      return ref.read(apiProvider).fetchMarketPrices(limit: 5000).then((rows) {
        final now = DateTime.now();
        return rows.where((price) {
          final age = now.difference(price.date).inDays;
          return age >= 0 && age <= 3;
        }).toList();
      });
    });

// ── Prediction ────────────────────────────────────────────────────────────────

final selectedCommodityProvider = StateProvider((ref) => 'Tomato');
final selectedHorizonProvider = StateProvider((ref) => 7);

final predictionProvider = FutureProvider.autoDispose<PricePrediction>((ref) {
  ref.watch(marketPricesRealtimeProvider);
  final commodity = ref.watch(selectedCommodityProvider);
  final days = ref.watch(selectedHorizonProvider);
  final location = ref.watch(userLocationProvider);
  return ref.read(apiProvider).fetchPrediction(commodity, location, days);
});

// ── Profit ────────────────────────────────────────────────────────────────────

final profitCommodityProvider = StateProvider((ref) => 'Tomato');

final profitAdviceProvider = FutureProvider.autoDispose<ProfitAdvice>((ref) {
  ref.watch(marketPricesRealtimeProvider);
  final commodity = ref.watch(profitCommodityProvider);
  final state = ref.watch(userLocationProvider);
  return ref.read(apiProvider).fetchProfitAdvice(commodity, state: state);
});

// ── Demand ────────────────────────────────────────────────────────────────────

final demandCropProvider = StateProvider((ref) => 'Tomato');

final demandProvider = FutureProvider.autoDispose<DemandResult>((ref) {
  ref.watch(marketPricesRealtimeProvider);
  final crop = ref.watch(demandCropProvider);
  final location = ref.watch(userLocationProvider);
  return ref.read(apiProvider).fetchDemand(crop, state: location);
});

// ── Alerts ────────────────────────────────────────────────────────────────────

final alertsProvider =
    StateNotifierProvider<AlertsNotifier, AsyncValue<List<CropAlert>>>((ref) {
      final notifier = AlertsNotifier(ref.read(apiProvider));
      final poller = Timer.periodic(
        const Duration(minutes: 5),
        (_) => unawaited(notifier.refresh()),
      );
      ref.listen<AsyncValue<int>>(marketPricesRealtimeProvider, (_, next) {
        if (next.hasValue) unawaited(notifier.refresh());
      });
      ref.listen<AsyncValue<int>>(alertsRealtimeProvider, (_, next) {
        if (next.hasValue) unawaited(notifier.refresh());
      });
      ref.onDispose(poller.cancel);
      return notifier;
    });

class AlertsNotifier extends StateNotifier<AsyncValue<List<CropAlert>>> {
  AlertsNotifier(this._api) : super(const AsyncValue.loading()) {
    _load();
  }
  final ApiService _api;

  static const _spikeThresholdPct = 10.0;
  static const _legacySpikeThresholdPct = 15.0;
  bool _evaluating = false;

  Future<void> _load() async {
    if (!state.hasValue) state = const AsyncValue.loading();
    try {
      final alerts = await _api.fetchAlerts();
      state = AsyncValue.data(alerts);
      unawaited(_evaluateAgainstLivePrices(alerts));
    } catch (e, s) {
      // Keep the last successful alert list visible through temporary refresh
      // failures. Only show the full-screen error when the first load fails.
      if (!state.hasValue) state = AsyncValue.error(e, s);
    }
  }

  /// Checks every active, not-yet-triggered alert against current market
  /// prices, and fires (persists + updates local state) any that now match.
  Future<void> _evaluateAgainstLivePrices(List<CropAlert> alerts) async {
    if (_evaluating) return;
    final pending = alerts.where(
      (a) =>
          a.isActive &&
          a.triggeredAt == null &&
          (a.type == AlertType.priceTarget ||
              a.type == AlertType.priceBelowTarget ||
              a.type == AlertType.priceRise ||
              a.type == AlertType.priceDrop ||
              a.type == AlertType.priceSpike),
    );
    if (pending.isEmpty) return;
    _evaluating = true;
    try {
      final profile = await _api.getProfile(rethrowOnError: true);
      final stateFilter = profile?['state']?.toString().trim();
      // A missing/failed farmer profile must never turn a personal alert into
      // a national price alert. Wait for the profile to be corrected instead.
      if (stateFilter == null || stateFilter.isEmpty) return;
      final byCommodity = <String, List<MarketPrice>>{};
      for (final commodity in pending.map((a) => a.commodity).toSet()) {
        try {
          byCommodity[commodity] = await _api.fetchMarketPrices(
            commodity: commodity,
            state: stateFilter,
            limit: 500,
          );
        } catch (_) {
          // Keep this crop's rules pending if its market data is unavailable.
        }
      }

      for (final alert in pending) {
        final createdDate = DateTime(
          alert.createdAt.year,
          alert.createdAt.month,
          alert.createdAt.day,
        );
        final recent = (byCommodity[alert.commodity] ?? []).where((price) {
          final age = DateTime.now().difference(price.date).inDays;
          // Never fire a newly-created rule from a price movement observed
          // before that rule existed. Arrival dates are date-only in Agmarknet.
          return age >= 0 &&
              age <= 3 &&
              price.date.isAfter(createdDate) &&
              price.modalPrice > 0;
        });
        MarketPrice? triggeredPrice;
        for (final price in recent) {
          final change = price.deltaPercent;
          final fires = switch (alert.type) {
            AlertType.priceTarget =>
              alert.targetPrice != null &&
                  price.modalPrice >= alert.targetPrice!,
            AlertType.priceBelowTarget =>
              alert.targetPrice != null &&
                  price.modalPrice <= alert.targetPrice!,
            AlertType.priceRise =>
              change != null && change >= _spikeThresholdPct,
            AlertType.priceDrop =>
              change != null && change <= -_spikeThresholdPct,
            AlertType.priceSpike =>
              change != null && change.abs() >= _legacySpikeThresholdPct,
            _ => false,
          };
          if (fires) {
            triggeredPrice = price;
            break;
          }
        }
        if (triggeredPrice == null || !mounted) continue;

        final change = triggeredPrice.deltaPercent;
        final detail = change == null
            ? '₹${triggeredPrice.modalPrice.toStringAsFixed(0)}/${triggeredPrice.unit} in ${triggeredPrice.market} (${triggeredPrice.date.toIso8601String().substring(0, 10)})'
            : '₹${triggeredPrice.modalPrice.toStringAsFixed(0)}/${triggeredPrice.unit} in ${triggeredPrice.market} (${change >= 0 ? '+' : ''}${change.toStringAsFixed(1)}%, ${triggeredPrice.date.toIso8601String().substring(0, 10)})';
        final message =
            '${alert.commodity}: ${alert.type == AlertType.priceDrop || alert.type == AlertType.priceBelowTarget ? 'price fell to' : 'price reached'} $detail';
        await _api.markAlertTriggered(alert.id, message);
        state = state.whenData(
          (list) => list
              .map(
                (a) => a.id == alert.id
                    ? CropAlert(
                        id: a.id,
                        type: a.type,
                        commodity: a.commodity,
                        message: message,
                        isRead: false,
                        isActive: false,
                        createdAt: a.createdAt,
                        targetPrice: a.targetPrice,
                        triggeredAt: DateTime.now(),
                      )
                    : a,
              )
              .toList(),
        );
      }
    } finally {
      _evaluating = false;
    }
  }

  Future<void> addAlert(
    AlertType type,
    String commodity,
    double? targetPrice,
  ) async {
    final alert = await _api.createAlert(type, commodity, targetPrice);
    state = state.whenData((list) => [alert, ...list]);
  }

  Future<void> addAlerts(
    AlertType type,
    List<String> commodities,
    double? targetPrice,
  ) async {
    final created = await _api.createAlerts(type, commodities, targetPrice);
    state = state.whenData((list) => [...created, ...list]);
  }

  Future<void> markRead(String id) async {
    await _api.markAlertRead(id);
    state = state.whenData(
      (list) => list
          .map(
            (a) => a.id == id
                ? CropAlert(
                    id: a.id,
                    type: a.type,
                    commodity: a.commodity,
                    message: a.message,
                    isRead: true,
                    isActive: a.isActive,
                    createdAt: a.createdAt,
                    targetPrice: a.targetPrice,
                    triggeredAt: a.triggeredAt,
                  )
                : a,
          )
          .toList(),
    );
  }

  Future<void> markAllRead() async {
    await _api.markAllAlertsRead();
    state = state.whenData(
      (list) => list
          .map(
            (a) => CropAlert(
              id: a.id,
              type: a.type,
              commodity: a.commodity,
              message: a.message,
              isRead: true,
              isActive: a.isActive,
              createdAt: a.createdAt,
              targetPrice: a.targetPrice,
              triggeredAt: a.triggeredAt,
            ),
          )
          .toList(),
    );
  }

  Future<void> delete(String id) async {
    await _api.deleteAlert(id);
  }

  void removeDeleted(String id) {
    state = state.whenData((list) => list.where((a) => a.id != id).toList());
  }

  Future<void> refresh() => _load();
}

// ── Chat ──────────────────────────────────────────────────────────────────────

final chatRoomsProvider = FutureProvider.autoDispose<List<ChatRoom>>((ref) {
  ref.watch(chatRoomsRealtimeProvider);
  return ref.read(apiProvider).fetchChatRooms();
});

final chatRoomProvider = FutureProvider.autoDispose.family<ChatRoom?, String>((
  ref,
  roomId,
) {
  ref.watch(chatRoomsRealtimeProvider);
  return ref.read(apiProvider).fetchChatRoom(roomId);
});

final chatMessagesProvider = StateNotifierProvider.autoDispose
    .family<ChatNotifier, List<ChatMessage>, String>((ref, roomId) {
      return ChatNotifier(ref.read(apiProvider), roomId);
    });

class ChatNotifier extends StateNotifier<List<ChatMessage>> {
  ChatNotifier(this._api, this._roomId) : super([]) {
    _load();
  }
  final ApiService _api;
  final String _roomId;
  static const _myId = 'me';
  RealtimeChannel? _messageChannel;
  Object? loadError;
  bool isLoading = true;

  Future<void> _load() async {
    isLoading = true;
    loadError = null;
    try {
      final msgs = await _api.fetchMessages(_roomId, _myId);
      if (!mounted) return;
      state = msgs;
      try {
        await _api.markChatRoomRead(_roomId);
      } catch (_) {
        // Messages remain readable; the badge will retry on next open.
      }
      _messageChannel = _api.subscribeToMessages(_roomId, (msg) {
        if (!mounted) return;
        final index = state.indexWhere((existing) => existing.id == msg.id);
        if (index >= 0) {
          final updated = [...state]..[index] = msg;
          state = updated;
        } else if (msg.senderId != _myId) {
          state = [...state, msg];
        }
      });
    } catch (error) {
      if (mounted) {
        loadError = error;
        state = [...state];
      }
    } finally {
      isLoading = false;
      if (mounted) state = [...state];
    }
  }

  Future<void> retryLoad() => _load();

  @override
  void dispose() {
    final channel = _messageChannel;
    if (channel != null) {
      unawaited(channel.unsubscribe().then<void>((_) {}));
    }
    super.dispose();
  }

  Future<bool> send(String text) async {
    // Optimistic update
    final optimistic = ChatMessage(
      id: 'pending_${DateTime.now().millisecondsSinceEpoch}',
      senderId: _myId,
      text: text,
      timestamp: DateTime.now(),
      isRead: false,
      status: MessageStatus.sending,
    );
    state = [...state, optimistic];

    late final ChatMessage sent;
    try {
      sent = await _api.sendMessage(_roomId, _myId, text);
    } catch (_) {
      if (mounted) {
        state = state.where((message) => message.id != optimistic.id).toList();
      }
      return false;
    }

    // Replace optimistic with real
    state = state.map((m) => m.id == optimistic.id ? sent : m).toList();

    return true;
  }
}

// ── Crop Reco ─────────────────────────────────────────────────────────────────

class CropRecoParams {
  final String soilType, season;
  final double temperature, rainfall;
  const CropRecoParams({
    required this.soilType,
    required this.season,
    required this.temperature,
    required this.rainfall,
  });
}

final cropRecoParamsProvider = StateProvider<CropRecoParams?>((ref) => null);

final cropRecoProvider = FutureProvider.autoDispose<List<CropRecoResult>>((
  ref,
) async {
  final params = ref.watch(cropRecoParamsProvider);
  if (params == null) return [];
  return ref
      .read(apiProvider)
      .fetchCropRecommendation(
        soilType: params.soilType,
        season: params.season,
        temperature: params.temperature,
        rainfall: params.rainfall,
        state: ref.watch(userLocationProvider),
      );
});

// ── Weather ───────────────────────────────────────────────────────────────────

final userLocationProvider = StateProvider<String>((ref) => '');

final weatherProvider = FutureProvider.autoDispose<WeatherData>((ref) {
  final location = ref.watch(userLocationProvider);
  final district = ref.watch(userDistrictProvider);
  final timer = Timer.periodic(const Duration(minutes: 15), (_) {
    ref.invalidateSelf();
  });
  ref.onDispose(timer.cancel);
  final weatherLocation = district.trim().isEmpty
      ? location
      : '$district, $location';
  return ref.read(apiProvider).fetchWeather(weatherLocation);
});

// ── App Status ────────────────────────────────────────────────────────────────

final backendStatusProvider = Provider<BackendStatus>((ref) {
  return BackendStatus(
    isSupabaseConnected: AppConfig.isSupabaseConfigured,
    isMlConnected: AppConfig.isMlConfigured,
  );
});

class BackendStatus {
  final bool isSupabaseConnected;
  final bool isMlConnected;
  const BackendStatus({
    required this.isSupabaseConnected,
    required this.isMlConnected,
  });
  bool get isFullyConnected => isSupabaseConnected && isMlConnected;
  String get modeLabel =>
      isSupabaseConnected ? '🟢 Connected' : '⚠️ Live data unavailable';
}
