import 'dart:convert';
import 'dart:math' as math;
import 'package:dio/dio.dart';
import 'package:supabase_flutter/supabase_flutter.dart';
import '../core/constants/app_config.dart';
import '../features/market/models/market_price.dart';
import '../features/prediction/models/price_prediction.dart';
import '../features/alerts/models/crop_alert.dart';
import '../features/chat/models/chat_models.dart';
import 'live_model_results.dart';

/// Single entry point for live Supabase and model services.
class ApiService {
  static final ApiService _i = ApiService._();
  factory ApiService() => _i;
  ApiService._();

  SupabaseClient get _db => Supabase.instance.client;
  // Allow the hosted ML service enough time to wake after an idle period.
  late final Dio _dio = Dio(
    BaseOptions(
      connectTimeout: const Duration(seconds: 10),
      receiveTimeout: const Duration(seconds: 60),
    ),
  );

  void _requireLiveBackend() {
    if (!AppConfig.isSupabaseConfigured || AppConfig.isAuthMock) {
      throw StateError(
        'Live data is unavailable. Configure Supabase and sign in.',
      );
    }
  }

  String _commodityKey(String value) {
    final key = value.toLowerCase().replaceAll(RegExp(r'[^a-z]'), '');
    return switch (key) {
      'tomatoes' => 'tomato',
      'onions' => 'onion',
      'potatoes' => 'potato',
      'chillies' || 'chili' || 'chilis' => 'chilli',
      'soyabean' || 'soyabeans' || 'soybeans' => 'soybean',
      'sugarcane' => 'sugarcane',
      _ => key,
    };
  }

  String _marketSeriesKey({
    required String commodity,
    required String state,
    required String district,
    required String market,
    required String variety,
    required String grade,
  }) => [
    _commodityKey(commodity),
    state.trim().toLowerCase(),
    district.trim().toLowerCase(),
    market.trim().toLowerCase(),
    variety.trim().toLowerCase(),
    grade.trim().toLowerCase(),
  ].join('\u001f');

  List<String> _commodityQueryValues(String commodity) {
    final key = _commodityKey(commodity);
    if (key == 'chilli') return ['Chillies', 'Chilli', 'Chili', 'Chilis'];
    if (key == 'soybean') {
      return ['Soybean', 'Soyabean', 'Soyabeans', 'Soybeans', 'Soya Bean'];
    }
    if (key == 'onion') return ['Onion', 'Onions'];
    if (key == 'potato') return ['Potato', 'Potatoes'];
    if (key == 'tomato') return ['Tomato', 'Tomatoes'];
    return [commodity];
  }

  Future<Options> get _mlOptions async {
    var session = _db.auth.currentSession;
    if (session == null) {
      throw StateError('Sign in is required to use this service.');
    }
    final nowSeconds = DateTime.now().millisecondsSinceEpoch ~/ 1000;
    final expiresAt = session.expiresAt;
    if (expiresAt != null && expiresAt <= nowSeconds + 60) {
      final refreshed = await _db.auth.refreshSession();
      session = refreshed.session;
      if (session == null) {
        throw StateError('Your sign-in expired. Sign in again to continue.');
      }
    }
    return Options(headers: {'Authorization': 'Bearer ${session.accessToken}'});
  }

  Future<List<Map<String, dynamic>>> _storedMarketRows(
    String commodity, {
    String? state,
  }) async {
    var query = _db
        .from('market_prices')
        .select('commodity,state,district,market,modal_price,arrival_date,unit')
        .not('source', 'in', '(seed_data,demo_data)');
    if (state != null && state.trim().isNotEmpty && state != 'All States') {
      query = query.eq('state', state);
    }
    query = query.inFilter('commodity', _commodityQueryValues(commodity));
    final rows = List<Map<String, dynamic>>.from(
      (await query.order('arrival_date', ascending: false).limit(5000))
          .map((row) => Map<String, dynamic>.from(row))
          .toList(),
    );
    return rows;
  }

  PricePrediction _estimateFromRows(
    String commodity,
    String state,
    int days,
    List<Map<String, dynamic>> rows,
  ) {
    final byDate = <String, List<double>>{};
    for (final row in rows) {
      final date = row['arrival_date']?.toString().substring(0, 10);
      final price = (row['modal_price'] as num?)?.toDouble();
      if (date != null && price != null && price > 0) {
        (byDate[date] ??= []).add(price);
      }
    }
    final dates = byDate.keys.toList()..sort();
    if (dates.isEmpty) throw StateError('No market prices are available.');
    if (dates.length < 3) {
      throw StateError(
        'Only ${dates.length} distinct market date(s) are available for $commodity in $state. At least 3 are required before showing a price forecast.',
      );
    }
    final series = dates
        .map(
          (d) => (
            DateTime.parse(d),
            byDate[d]!.reduce((a, b) => a + b) / byDate[d]!.length,
          ),
        )
        .toList();
    final latest = series.last.$2;
    if (DateTime.now().difference(series.last.$1).inDays > 3) {
      throw StateError('The latest market price is older than three days.');
    }
    final xMean =
        series
            .map((p) => p.$1.difference(series.first.$1).inDays.toDouble())
            .reduce((a, b) => a + b) /
        series.length;
    final yMean =
        series.map((p) => p.$2).reduce((a, b) => a + b) / series.length;
    final denominator = series.fold<double>(
      0,
      (sum, p) =>
          sum + math.pow(p.$1.difference(series.first.$1).inDays - xMean, 2),
    );
    final slope = series.length < 2 || denominator == 0
        ? 0.0
        : series.fold<double>(
                0,
                (sum, p) =>
                    sum +
                    (p.$1.difference(series.first.$1).inDays - xMean) *
                        (p.$2 - yMean),
              ) /
              denominator;
    final dailyRate = (slope / latest).clamp(-0.02, 0.02);
    final points = List.generate(days, (i) {
      final price = latest * math.pow(1 + dailyRate, i + 1);
      final band = math.min(0.25, 0.08 + (i + 1) * 0.005);
      return PriceForecastPoint(
        date: DateTime.now().add(Duration(days: i + 1)),
        price: price.toDouble(),
        lowerBound: price * (1 - band),
        upperBound: price * (1 + band),
      );
    });
    return PricePrediction(
      commodity: commodity,
      market: state,
      points: points,
      confidence: null,
      unit: rows.first['unit'] == null
          ? 'INR/quintal'
          : '${rows.first['unit']}',
      generatedAt: DateTime.now(),
      sourceDate: series.last.$1,
      isEstimate: true,
      historyDays: dates.length,
    );
  }

  // ── Market Prices ─────────────────────────────────────────────────────────

  Future<List<MarketPrice>> fetchMarketPrices({
    String? state,
    String? commodity,
    String? district,
    int limit = 20,
  }) async {
    _requireLiveBackend();

    try {
      var query = _db.from('market_prices').select();
      query = query.not('source', 'in', '(seed_data,demo_data)');
      if (state != null && state != 'All States') {
        query = query.eq('state', state);
      }
      if (district != null && district != 'All Districts') {
        query = query.eq('district', district);
      }
      if (commodity != null && commodity != 'All') {
        query = query.inFilter('commodity', _commodityQueryValues(commodity));
      }

      // The table carries one row per (commodity, market) per arrival date.
      // Keep enough history to return the latest row per market and its prior
      // price, which is needed to calculate real price changes and spike alerts.
      final seen = <String>{};
      final result = <MarketPrice>[];
      final previousPrices = <String, double>{};
      const pageSize = 500;
      const maxRows = 5000;
      for (var offset = 0; offset < maxRows; offset += pageSize) {
        final data = await query
            .order('arrival_date', ascending: false)
            .range(offset, offset + pageSize - 1);
        if ((data as List).isEmpty) break;
        for (final row in data) {
          final variety = row['variety']?.toString() ?? '';
          final grade = row['grade']?.toString() ?? '';
          final key = _marketSeriesKey(
            commodity: row['commodity']?.toString() ?? '',
            state: row['state']?.toString() ?? '',
            district: row['district']?.toString() ?? '',
            market: row['market']?.toString() ?? '',
            variety: variety,
            grade: grade,
          );
          final modalPrice = (row['modal_price'] as num).toDouble();
          if (!seen.add(key)) {
            // Rows are newest first, so the second row for a market is its prior
            // available price. Update the latest record already in the result.
            if (!previousPrices.containsKey(key)) {
              previousPrices[key] = modalPrice;
              final index = result.indexWhere(
                (price) =>
                    _marketSeriesKey(
                      commodity: price.commodity,
                      state: price.state,
                      district: price.district,
                      market: price.market,
                      variety: price.variety,
                      grade: price.grade,
                    ) ==
                    key,
              );
              if (index >= 0) {
                final latest = result[index];
                result[index] = MarketPrice(
                  id: latest.id,
                  commodity: latest.commodity,
                  variety: latest.variety,
                  grade: latest.grade,
                  market: latest.market,
                  state: latest.state,
                  district: latest.district,
                  minPrice: latest.minPrice,
                  maxPrice: latest.maxPrice,
                  modalPrice: latest.modalPrice,
                  unit: latest.unit,
                  date: latest.date,
                  source: latest.source,
                  previousModalPrice: modalPrice,
                );
              }
            }
            continue;
          }
          if (result.length < limit) {
            result.add(
              MarketPrice(
                id: row['id'],
                commodity: row['commodity'],
                variety: variety,
                grade: grade,
                market: row['market'],
                state: row['state'],
                district: row['district'] ?? '',
                minPrice: (row['min_price'] as num).toDouble(),
                maxPrice: (row['max_price'] as num).toDouble(),
                modalPrice: modalPrice,
                unit: row['unit'] ?? 'quintal',
                date: DateTime.parse(row['arrival_date']),
                source: row['source'] ?? 'agmarknet',
              ),
            );
          }
        }
        if (result.length >= limit &&
            result.every(
              (price) => previousPrices.containsKey(
                _marketSeriesKey(
                  commodity: price.commodity,
                  state: price.state,
                  district: price.district,
                  market: price.market,
                  variety: price.variety,
                  grade: price.grade,
                ),
              ),
            )) {
          break;
        }
        if (data.length < pageSize) break;
      }
      return result;
    } catch (_) {
      // Surface live-data failures so they aren't mistaken for real prices.
      rethrow;
    }
  }

  Future<List<MapEntry<DateTime, double>>> fetchPriceHistory(
    String commodity, {
    int days = 30,
  }) async {
    _requireLiveBackend();

    try {
      final data = await _db
          .from('market_prices')
          .select('commodity, modal_price, arrival_date')
          .not('source', 'in', '(seed_data,demo_data)')
          .inFilter('commodity', _commodityQueryValues(commodity))
          .order('arrival_date', ascending: false)
          .limit(5000);
      final byDate = <String, List<double>>{};
      for (final row in (data as List)) {
        (byDate[row['arrival_date'] as String] ??= <double>[]).add(
          (row['modal_price'] as num).toDouble(),
        );
      }
      final dates = byDate.keys.toList()..sort();
      return dates.skip(dates.length > days ? dates.length - days : 0).map((
        date,
      ) {
        final values = byDate[date]!;
        return MapEntry(
          DateTime.parse(date),
          values.reduce((a, b) => a + b) / values.length,
        );
      }).toList();
    } catch (_) {
      rethrow;
    }
  }

  // ── ML Prediction (calls Railway ML service) ──────────────────────────────

  Future<PricePrediction> fetchPrediction(
    String commodity,
    String state,
    int days,
  ) async {
    _requireLiveBackend();
    try {
      if (!AppConfig.isMlConfigured) {
        throw StateError('ML service is not configured.');
      }
      // Call ML service
      final resp = await _dio.post(
        '${AppConfig.mlServiceUrl}/predict',
        data: {'commodity': commodity, 'state': state, 'days': days},
        options: await _mlOptions,
      );

      final pts = (resp.data['points'] as List)
          .map(
            (p) => PriceForecastPoint(
              date: DateTime.parse(p['date']),
              price: (p['price'] as num).toDouble(),
              // Sparse-history baselines have no validated interval; the
              // chart uses the point only and hides the interval band.
              lowerBound:
                  (p['lowerBound'] as num?)?.toDouble() ??
                  (p['price'] as num).toDouble(),
              upperBound:
                  (p['upperBound'] as num?)?.toDouble() ??
                  (p['price'] as num).toDouble(),
            ),
          )
          .toList();

      if (pts.isEmpty) {
        throw const FormatException(
          'Forecast service returned no prediction points.',
        );
      }

      final validation = resp.data['validation'];
      final validationMap = validation is Map ? validation : null;
      final validationModel = validationMap?['model'];
      final validationMetrics = validationModel is Map ? validationModel : null;
      final validationMape = validationMetrics?['mapePct'];

      final pred = PricePrediction(
        commodity: commodity,
        market: resp.data['state']?.toString() ?? state,
        points: pts,
        confidence: (resp.data['confidence'] as num?)?.toDouble(),
        unit: resp.data['unit'] ?? 'INR/quintal',
        generatedAt:
            DateTime.tryParse(
              resp.data['generatedAt']?.toString() ?? '',
            )?.toLocal() ??
            DateTime.now(),
        sourceDate: DateTime.tryParse(
          resp.data['lastObservedDate']?.toString() ?? '',
        ),
        isEstimate: resp.data['estimateOnly'] == true,
        historyDays: (resp.data['historyDays'] as num?)?.toInt(),
        modelName: resp.data['modelName']?.toString(),
        backtestMapePct: validationMape is num
            ? validationMape.toDouble()
            : null,
        backtestObservations: (validationMap?['observations'] as num?)?.toInt(),
        backtestHorizonDays: (validationMap?['foldSizeDays'] as num?)?.toInt(),
        beatsPersistenceBaseline:
            validationMap?['beatsBaselineByRmse'] as bool?,
        hasPredictionInterval: resp.data['intervalAvailable'] != false,
      );

      return pred;
    } catch (_) {
      // Do not silently substitute the old trend estimate for a trained
      // forecast; it would make app results misleading for research use.
      rethrow;
    }
  }

  // ── Profit Advice (calls ML service) ─────────────────────────────────────

  Future<ProfitAdvice> fetchProfitAdvice(
    String commodity, {
    String state = 'All States',
  }) async {
    _requireLiveBackend();
    try {
      if (!AppConfig.isMlConfigured) {
        throw StateError('ML service is not configured.');
      }
      final resp = await _dio.post(
        '${AppConfig.mlServiceUrl}/profit',
        data: {'commodity': commodity, 'state': state},
        options: await _mlOptions,
      );
      final d = resp.data;
      return ProfitAdvice(
        decision: ProfitDecision.values.firstWhere(
          (e) => e.name == (d['decision'] ?? 'hold7'),
          orElse: () => ProfitDecision.hold7,
        ),
        currentPrice: (d['currentPrice'] as num).toDouble(),
        projectedPrice: (d['projectedPrice'] as num).toDouble(),
        priceChangePct: (d['priceChangePct'] as num).toDouble(),
        confidence: (d['confidence'] as num?)?.toInt(),
        reason: d['reason'] ?? '',
        factors: List<String>.from(d['factors'] ?? []),
        sourceDate: DateTime.tryParse(d['lastObservedDate']?.toString() ?? ''),
        isEstimate: d['estimateOnly'] == true,
        historyDays: (d['historyDays'] as num?)?.toInt(),
      );
    } catch (_) {
      final rows = await _storedMarketRows(commodity, state: state);
      final forecast = _estimateFromRows(commodity, state, 14, rows);
      final byDate = <String, List<double>>{};
      for (final row in rows) {
        final day = row['arrival_date']?.toString().substring(0, 10);
        final price = (row['modal_price'] as num?)?.toDouble();
        if (day != null && price != null) (byDate[day] ??= []).add(price);
      }
      final latestDay = (byDate.keys.toList()..sort()).last;
      if (byDate.length < 3) {
        throw StateError(
          'Only ${byDate.length} distinct market date(s) are available for $commodity. At least 3 are required before giving profit advice.',
        );
      }
      if (DateTime.now().difference(DateTime.parse(latestDay)).inDays > 3) {
        throw StateError(
          'The latest market activity is older than three days.',
        );
      }
      final current =
          byDate[latestDay]!.reduce((a, b) => a + b) /
          byDate[latestDay]!.length;
      final projected = forecast.points[6].price;
      final priceChangePct = (projected - current) / current * 100;
      return ProfitAdvice(
        decision: priceChangePct > 3
            ? ProfitDecision.hold7
            : ProfitDecision.sellNow,
        currentPrice: current,
        projectedPrice: projected,
        priceChangePct: priceChangePct,
        confidence: forecast.confidence == null
            ? null
            : (forecast.confidence! * 100).round(),
        reason: priceChangePct > 3
            ? 'The available market-price estimate points upward; it excludes farm and selling costs.'
            : 'The available market-price estimate is steady; compare current offers. It excludes farm and selling costs.',
        factors: [
          'Calculated from recorded market prices',
          'Estimate based on the available price history',
        ],
        sourceDate: forecast.sourceDate,
        isEstimate: true,
        historyDays: byDate.length,
      );
    }
  }

  // ── Demand (calls ML service) ─────────────────────────────────────────────

  Future<DemandResult> fetchDemand(
    String commodity, {
    String state = 'All States',
  }) async {
    _requireLiveBackend();
    try {
      if (!AppConfig.isMlConfigured) {
        throw StateError('ML service is not configured.');
      }
      final resp = await _dio.post(
        '${AppConfig.mlServiceUrl}/demand',
        data: {'commodity': commodity, 'state': state},
        options: await _mlOptions,
      );
      final d = resp.data;
      return DemandResult(
        commodity: commodity,
        demandLevel: d['demandLevel'],
        demandIndex: (d['demandIndex'] as num).toDouble(),
        trend: d['trend'],
        peakDays: (d['peakExpectedDays'] as num?)?.toInt(),
        weeklyDemand: List<double>.from(
          (d['weeklyDemand'] ?? []).map((v) => (v as num).toDouble()),
        ),
        regions: (d['regions'] as List? ?? [])
            .map(
              (r) => RegionDemand(r['region'], (r['demand'] as num).toDouble()),
            )
            .toList(),
        sourceDate: DateTime.tryParse(d['lastObservedDate']?.toString() ?? ''),
        isEstimate: d['estimateOnly'] == true,
        historyDays: (d['historyDays'] as num?)?.toInt(),
      );
    } catch (_) {
      final rows = await _storedMarketRows(commodity, state: state);
      if (rows.isEmpty) throw StateError('No market activity is available.');
      final byDate = <String, Set<String>>{};
      final regions = <String, Set<String>>{};
      for (final row in rows) {
        final day = row['arrival_date']?.toString().substring(0, 10);
        final market = row['market']?.toString() ?? '';
        if (day == null || market.isEmpty) continue;
        final marketKey =
            '${row['state']?.toString().toLowerCase() ?? ''}|${row['district']?.toString().toLowerCase() ?? ''}|${market.toLowerCase()}';
        (byDate[day] ??= <String>{}).add(marketKey);
      }
      final latestDay = (byDate.keys.toList()..sort()).last;
      if (byDate.length < 3) {
        throw StateError(
          'Only ${byDate.length} distinct market date(s) are available for $commodity. At least 3 are required before estimating market activity.',
        );
      }
      final latestAge = DateTime.now()
          .difference(DateTime.parse(latestDay))
          .inDays;
      if (latestAge < 0 || latestAge > 3) {
        throw StateError(
          'The latest market activity is older than three days.',
        );
      }
      for (final row in rows.where(
        (r) => r['arrival_date'].toString().startsWith(latestDay),
      )) {
        final district = row['district']?.toString().trim() ?? '';
        final rowState = row['state']?.toString().trim() ?? '';
        final region = district.isEmpty
            ? rowState
            : state.trim().isEmpty || state == 'All States'
            ? '$district, $rowState'
            : district;
        final market = row['market']?.toString() ?? '';
        if (region.isNotEmpty && market.isNotEmpty) {
          (regions[region] ??= <String>{}).add(
            '${row['state']?.toString().toLowerCase() ?? ''}|${district.toLowerCase()}|${market.toLowerCase()}',
          );
        }
      }
      final maxMarkets = byDate.values
          .map((v) => v.length)
          .fold<int>(1, math.max);
      final index = (byDate[latestDay]!.length / maxMarkets).clamp(0.0, 1.0);
      final rankedRegions = regions.entries.toList()
        ..sort((a, b) => b.value.length.compareTo(a.value.length));
      final totalRegionMarkets = rankedRegions.fold<int>(
        0,
        (sum, entry) => sum + entry.value.length,
      );
      return DemandResult(
        commodity: commodity,
        demandLevel: index >= 0.7
            ? 'HIGH'
            : index >= 0.4
            ? 'MEDIUM'
            : 'LOW',
        demandIndex: index,
        trend: 'STABLE',
        peakDays: null,
        weeklyDemand: List<double>.filled(7, index),
        regions: rankedRegions
            .take(5)
            .map(
              (e) => RegionDemand(
                e.key,
                (e.value.length /
                        (totalRegionMarkets == 0 ? 1 : totalRegionMarkets))
                    .clamp(0.0, 1.0),
              ),
            )
            .toList(),
        sourceDate: DateTime.parse(latestDay),
        isEstimate: true,
        historyDays: byDate.length,
      );
    }
  }

  // ── Alerts (Supabase) ─────────────────────────────────────────────────────

  Future<List<CropAlert>> fetchAlerts() async {
    _requireLiveBackend();

    try {
      final uid = _db.auth.currentUser?.id;
      if (uid == null) return [];
      final data = await _db
          .from('alerts')
          .select()
          .eq('farmer_id', uid)
          .order('created_at', ascending: false)
          .limit(50);

      return (data as List)
          .map(
            (row) => CropAlert(
              id: row['id'],
              type: _alertTypeFromString(row['type']),
              commodity: row['commodity'],
              message: row['message'] ?? '',
              isRead: row['is_read'] ?? false,
              isActive: row['is_active'] ?? true,
              createdAt: DateTime.parse(row['created_at']),
              targetPrice: row['target_price'] != null
                  ? (row['target_price'] as num).toDouble()
                  : null,
              triggeredAt: row['triggered_at'] != null
                  ? DateTime.parse(row['triggered_at'])
                  : null,
            ),
          )
          .toList();
    } catch (_) {
      rethrow;
    }
  }

  Future<CropAlert> createAlert(
    AlertType type,
    String commodity,
    double? targetPrice,
  ) async {
    final created = await createAlerts(type, [commodity], targetPrice);
    return created.single;
  }

  Future<List<CropAlert>> createAlerts(
    AlertType type,
    List<String> commodities,
    double? targetPrice,
  ) async {
    _requireLiveBackend();
    if (commodities.isEmpty) return [];
    final uid = _db.auth.currentUser?.id;
    if (uid == null) throw StateError('Not authenticated');

    String messageFor(String commodity) => type == AlertType.priceTarget
        ? 'Alert when $commodity reaches or rises above ₹${targetPrice?.toStringAsFixed(0)}/qtl'
        : type == AlertType.priceBelowTarget
        ? 'Alert when $commodity falls to or below ₹${targetPrice?.toStringAsFixed(0)}/qtl'
        : type == AlertType.priceRise
        ? 'Alert when $commodity price rises by 10% or more'
        : type == AlertType.priceDrop
        ? 'Alert when $commodity price falls by 10% or more'
        : 'Alert for ${type.name} on $commodity';

    final rows = await _db
        .from('alerts')
        .insert(
          commodities
              .toSet()
              .map(
                (commodity) => {
                  'farmer_id': uid,
                  'type': _alertTypeToString(type),
                  'commodity': commodity,
                  'target_price': targetPrice,
                  'message': messageFor(commodity),
                  'is_read': false,
                  'is_active': true,
                },
              )
              .toList(),
        )
        .select();

    return (rows as List)
        .map(
          (row) => CropAlert(
            id: row['id'],
            type: type,
            commodity: row['commodity'],
            message: row['message'] ?? '',
            isRead: row['is_read'] ?? false,
            isActive: row['is_active'] ?? true,
            createdAt: DateTime.parse(row['created_at']),
            targetPrice: row['target_price'] == null
                ? null
                : (row['target_price'] as num).toDouble(),
            triggeredAt: row['triggered_at'] == null
                ? null
                : DateTime.parse(row['triggered_at']),
          ),
        )
        .toList();
  }

  Future<void> deleteAlert(String id) async {
    _requireLiveBackend();
    try {
      await _db.from('alerts').delete().eq('id', id);
    } catch (_) {
      rethrow;
    }
  }

  Future<void> markAlertRead(String id) async {
    _requireLiveBackend();
    try {
      await _db.from('alerts').update({'is_read': true}).eq('id', id);
    } catch (_) {
      rethrow;
    }
  }

  Future<void> markAlertTriggered(String id, String message) async {
    _requireLiveBackend();
    try {
      await _db
          .from('alerts')
          .update({
            'triggered_at': DateTime.now().toIso8601String(),
            'message': message,
            'is_read': false,
            'is_active': false,
          })
          .eq('id', id);
    } catch (_) {
      rethrow;
    }
  }

  Future<void> markAllAlertsRead() async {
    _requireLiveBackend();
    final uid = _db.auth.currentUser?.id;
    if (uid == null) return;
    try {
      await _db.from('alerts').update({'is_read': true}).eq('farmer_id', uid);
    } catch (_) {
      rethrow;
    }
  }

  // ── Chat Rooms (Supabase) ─────────────────────────────────────────────────

  Future<List<ChatRoom>> fetchChatRooms() async {
    _requireLiveBackend();

    try {
      final uid = _db.auth.currentUser?.id;
      if (uid == null) return [];
      final data = await _db
          .from('chat_rooms')
          .select()
          .or('farmer_id.eq.$uid,buyer_id.eq.$uid')
          .order('last_message_time', ascending: false);

      return (data as List).map((row) {
        final isFarmer = row['farmer_id'] == uid;
        return ChatRoom(
          roomId: row['id'],
          otherUserId: isFarmer ? row['buyer_id'] : row['farmer_id'],
          otherUserName: row['other_user_name'] ?? 'Buyer',
          otherUserRole: 'Buyer',
          lastMessage: row['last_message'] ?? '',
          lastMessageTime: DateTime.parse(
            row['last_message_time'] ?? DateTime.now().toIso8601String(),
          ),
          unreadCount: isFarmer
              ? (row['farmer_unread'] ?? 0)
              : (row['buyer_unread'] ?? 0),
          cropTopic: row['crop_topic'],
        );
      }).toList();
    } catch (_) {
      rethrow;
    }
  }

  Future<ChatRoom?> fetchChatRoom(String roomId) async {
    _requireLiveBackend();
    final uid = _db.auth.currentUser?.id;
    if (uid == null) throw StateError('Sign in to view this chat.');
    final row = await _db
        .from('chat_rooms')
        .select()
        .eq('id', roomId)
        .maybeSingle();
    if (row == null || (row['farmer_id'] != uid && row['buyer_id'] != uid)) {
      return null;
    }
    final isFarmer = row['farmer_id'] == uid;
    return ChatRoom(
      roomId: row['id'],
      otherUserId: isFarmer ? row['buyer_id'] : row['farmer_id'],
      otherUserName: row['other_user_name'] ?? (isFarmer ? 'Buyer' : 'Farmer'),
      otherUserRole: isFarmer ? 'Buyer' : 'Farmer',
      lastMessage: row['last_message'] ?? '',
      lastMessageTime:
          DateTime.tryParse(row['last_message_time']?.toString() ?? '') ??
          DateTime.now(),
      unreadCount:
          ((isFarmer ? row['farmer_unread'] : row['buyer_unread']) as num?)
              ?.toInt() ??
          0,
      cropTopic: row['crop_topic'],
    );
  }

  Future<void> markChatRoomRead(String roomId) async {
    _requireLiveBackend();
    await _db.rpc('mark_chat_room_read', params: {'p_room_id': roomId});
  }

  // ── Messages (Supabase Realtime) ──────────────────────────────────────────

  Future<List<ChatMessage>> fetchMessages(String roomId, String myId) async {
    _requireLiveBackend();

    try {
      final data = await _db
          .from('messages')
          .select()
          .eq('room_id', roomId)
          .order('created_at');

      final uid = _db.auth.currentUser?.id ?? myId;
      return (data as List)
          .map(
            (row) => ChatMessage(
              id: row['id'],
              senderId: row['sender_id'] == uid ? 'me' : row['sender_id'],
              text: row['text'],
              timestamp: DateTime.parse(row['created_at']),
              isRead: row['is_read'] ?? false,
              status: _statusFromString(row['status']),
            ),
          )
          .toList();
    } catch (_) {
      rethrow;
    }
  }

  Future<ChatMessage> sendMessage(
    String roomId,
    String myId,
    String text,
  ) async {
    _requireLiveBackend();

    try {
      final uid = _db.auth.currentUser?.id;
      if (uid == null) throw Exception('Not authenticated');

      final response = await _db.rpc(
        'send_chat_message',
        params: {'p_room_id': roomId, 'p_text': text},
      );
      final data = Map<String, dynamic>.from(response as Map);

      return ChatMessage(
        id: data['id'],
        senderId: 'me',
        text: text,
        timestamp: DateTime.parse(data['created_at']),
        isRead: false,
        status: MessageStatus.sent,
      );
    } catch (_) {
      rethrow;
    }
  }

  /// Subscribe to new messages in a room (Realtime)
  RealtimeChannel subscribeToMessages(
    String roomId,
    void Function(ChatMessage) onMessage,
  ) {
    final uid = _db.auth.currentUser?.id ?? 'me';
    return _db
        .channel('messages:$roomId')
        .onPostgresChanges(
          event: PostgresChangeEvent.all,
          schema: 'public',
          table: 'messages',
          filter: PostgresChangeFilter(
            type: PostgresChangeFilterType.eq,
            column: 'room_id',
            value: roomId,
          ),
          callback: (payload) {
            final row = payload.newRecord;
            final msg = ChatMessage(
              id: row['id'],
              senderId: row['sender_id'] == uid ? 'me' : row['sender_id'],
              text: row['text'],
              timestamp: DateTime.parse(row['created_at']),
              isRead: row['is_read'] ?? false,
              status: _statusFromString(row['status']),
            );
            onMessage(msg);
          },
        )
        .subscribe();
  }

  // ── Crop Recommendation (ML service) ─────────────────────────────────────

  Future<List<CropRecoResult>> fetchCropRecommendation({
    required String soilType,
    required String season,
    required double temperature,
    required double rainfall,
    required String state,
    String district = '',
  }) async {
    _requireLiveBackend();
    try {
      if (!AppConfig.isMlConfigured) {
        throw StateError('ML service is not configured.');
      }
      final resp = await _dio.post(
        '${AppConfig.mlServiceUrl}/crop-reco',
        data: {
          'soilType': soilType,
          'season': season,
          'temperature': temperature,
          'rainfall': rainfall,
          'state': state.isEmpty ? 'All States' : state,
          'district': district,
        },
        options: await _mlOptions,
      );
      final recommendations = (resp.data['recommendations'] as List)
          .map(
            (r) => CropRecoResult(
              name: r['crop'] ?? r['name'],
              emoji: r['emoji'] ?? '🌱',
              matchScore: (r['matchScore'] as num).toDouble(),
              description: r['reason'] ?? r['description'] ?? '',
              duration: r['duration'] ?? '90-120 days',
              waterReq: r['waterRequirement'] ?? 'Medium',
            ),
          )
          .toList();
      if (recommendations.isEmpty) {
        throw const FormatException(
          'Crop recommendation service returned no results.',
        );
      }
      return recommendations;
    } catch (_) {
      rethrow;
    }
  }

  // ── Voice Query (ML service) ──────────────────────────────────────────────

  Future<VoiceResponse> processVoiceQuery(String query, String language) async {
    _requireLiveBackend();
    if (!AppConfig.isMlConfigured) {
      throw StateError('Live assistant is not configured.');
    }

    try {
      final resp = await _dio.post(
        '${AppConfig.mlServiceUrl}/voice',
        data: {'query': query, 'language': language},
        options: await _mlOptions,
      );
      return VoiceResponse(
        intent: resp.data['intent'],
        answer: resp.data['answer'],
      );
    } catch (_) {
      rethrow;
    }
  }

  // ── Weather (OpenWeather) ─────────────────────────────────────────────────

  Future<WeatherData> fetchWeather(String location) async {
    if (location.trim().isEmpty || location == 'All States') {
      throw StateError('Choose your state in Profile to load local weather.');
    }
    try {
      if (AppConfig.openWeatherKey.isNotEmpty &&
          !AppConfig.openWeatherKey.contains('YOUR_')) {
        final resp = await _dio.get(
          'https://api.openweathermap.org/data/2.5/weather',
          queryParameters: {
            'q': '$location,IN',
            'appid': AppConfig.openWeatherKey,
            'units': 'metric',
          },
        );
        final d = resp.data;
        return WeatherData(
          temperature: (d['main']['temp'] as num).round(),
          humidity: (d['main']['humidity'] as num).round(),
          description: d['weather'][0]['description'],
          icon: _weatherEmoji(d['weather'][0]['main']),
        );
      }
      return await _fetchOpenMeteoWeather(location);
    } catch (_) {
      try {
        return await _fetchOpenMeteoWeather(location);
      } catch (_) {
        rethrow;
      }
    }
  }

  Future<WeatherData> _fetchOpenMeteoWeather(String location) async {
    final parts = location.split(',').map((part) => part.trim()).toList();
    final name = parts.first;
    final geo = await _dio.get(
      'https://geocoding-api.open-meteo.com/v1/search',
      queryParameters: {
        'name': name,
        'countryCode': 'IN',
        'count': 1,
        'language': 'en',
        'format': 'json',
      },
    );
    final results = geo.data['results'] as List? ?? [];
    if (results.isEmpty && parts.length > 1) {
      return _fetchOpenMeteoWeather(parts.last);
    }
    if (results.isEmpty) {
      throw StateError('Could not find live weather for $location.');
    }
    final place = results.first;
    final weather = await _dio.get(
      'https://api.open-meteo.com/v1/forecast',
      queryParameters: {
        'latitude': place['latitude'],
        'longitude': place['longitude'],
        'current': 'temperature_2m,relative_humidity_2m,weather_code',
        'timezone': 'auto',
      },
    );
    final current = weather.data['current'];
    final code = (current['weather_code'] as num).toInt();
    final condition = _openMeteoCondition(code);
    return WeatherData(
      temperature: (current['temperature_2m'] as num).round(),
      humidity: (current['relative_humidity_2m'] as num).round(),
      description: condition,
      icon: _weatherEmoji(condition),
    );
  }

  String _openMeteoCondition(int code) {
    if (code == 0) return 'Clear';
    if (code <= 3) return 'Clouds';
    if (code == 45 || code == 48) return 'Mist';
    if (code >= 51 && code <= 67 || code >= 80 && code <= 82) return 'Rain';
    if (code >= 71 && code <= 77) return 'Snow';
    if (code >= 95) return 'Thunderstorm';
    return 'Clouds';
  }

  // ── Farmer Profile ────────────────────────────────────────────────────────

  Future<void> saveProfile(Map<String, dynamic> data) async {
    _requireLiveBackend();
    try {
      final uid = _db.auth.currentUser?.id;
      if (uid == null) return;
      await _db.from('farmers').upsert({
        'id': uid,
        'name': data['name'],
        'email': _db.auth.currentUser?.email,
        'state': data['state'],
        'district': data['district'],
        'crops': data['crops'],
        'language': data['language'],
        'updated_at': DateTime.now().toIso8601String(),
      });
    } catch (e) {
      rethrow;
    }
  }

  Future<Map<String, dynamic>?> getProfile({
    bool rethrowOnError = false,
  }) async {
    _requireLiveBackend();
    try {
      final uid = _db.auth.currentUser?.id;
      if (uid == null) return null;
      return await _db.from('farmers').select().eq('id', uid).maybeSingle();
    } catch (_) {
      if (rethrowOnError) rethrow;
      return null;
    }
  }

  // ── Agmarknet Sync ────────────────────────────────────────────────────────

  Future<int> syncPricesForState(
    String state, {
    String commodity = 'All',
  }) async {
    if (!AppConfig.isMlConfigured) {
      throw StateError('Live market service is not configured.');
    }

    try {
      final resp = await _dio.post(
        '${AppConfig.mlServiceUrl}/market/prices',
        data: {'state': state, 'commodity': commodity, 'limit': 500},
        options: await _mlOptions,
      );

      final latestArrival = DateTime.tryParse(
        resp.data['latestArrivalDate']?.toString() ?? '',
      );
      if (latestArrival == null ||
          DateTime.now().difference(latestArrival) > const Duration(days: 3)) {
        throw StateError('Market source has no recent observation.');
      }
      return (resp.data['records'] as num?)?.toInt() ?? 0;
    } catch (_) {
      rethrow;
    }
  }

  // ── Helpers ───────────────────────────────────────────────────────────────

  AlertType _alertTypeFromString(String s) {
    switch (s.toUpperCase()) {
      case 'PRICE_RISE':
        return AlertType.priceRise;
      case 'PRICE_DROP':
        return AlertType.priceDrop;
      case 'PRICE_BELOW_TARGET':
        return AlertType.priceBelowTarget;
      case 'PRICE_SPIKE':
        return AlertType.priceSpike;
      case 'PRICE_TARGET':
        return AlertType.priceTarget;
      case 'DEMAND_HIGH':
        return AlertType.demandHigh;
      case 'NEW_BUYER':
        return AlertType.newBuyer;
      case 'WEATHER':
        return AlertType.weather;
      default:
        return AlertType.priceTarget;
    }
  }

  String _alertTypeToString(AlertType type) {
    switch (type) {
      case AlertType.priceTarget:
        return 'PRICE_TARGET';
      case AlertType.priceBelowTarget:
        return 'PRICE_BELOW_TARGET';
      case AlertType.priceRise:
        return 'PRICE_RISE';
      case AlertType.priceDrop:
        return 'PRICE_DROP';
      case AlertType.priceSpike:
        return 'PRICE_SPIKE';
      case AlertType.demandHigh:
        return 'DEMAND_HIGH';
      case AlertType.newBuyer:
        return 'NEW_BUYER';
      case AlertType.weather:
        return 'WEATHER';
    }
  }

  MessageStatus _statusFromString(String? s) {
    switch (s) {
      case 'read':
        return MessageStatus.read;
      case 'delivered':
        return MessageStatus.delivered;
      case 'sending':
        return MessageStatus.sending;
      default:
        return MessageStatus.sent;
    }
  }

  String _weatherEmoji(String main) {
    switch (main.toLowerCase()) {
      case 'clear':
        return '☀️';
      case 'clouds':
        return '⛅';
      case 'rain':
        return '🌧️';
      case 'drizzle':
        return '🌦️';
      case 'thunderstorm':
        return '⛈️';
      case 'snow':
        return '❄️';
      case 'mist':
      case 'haze':
      case 'fog':
        return '🌫️';
      default:
        return '🌤️';
    }
  }
}
