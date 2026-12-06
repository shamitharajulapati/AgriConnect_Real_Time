import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shimmer/shimmer.dart';
import '../../../core/constants/app_colors.dart';
import '../../../core/constants/india_states_districts.dart';
import '../../../services/providers.dart';
import '../models/market_price.dart';
import '../../../core/l10n/crop_names.dart';

class MarketScreen extends ConsumerStatefulWidget {
  const MarketScreen({super.key});

  @override
  ConsumerState<MarketScreen> createState() => _MarketScreenState();
}

class _MarketScreenState extends ConsumerState<MarketScreen> {
  Timer? _refreshTimer;

  @override
  void initState() {
    super.initState();
    _refreshTimer = Timer.periodic(const Duration(minutes: 15), (_) {
      _refreshMarketPrices();
    });
  }

  @override
  void dispose() {
    _refreshTimer?.cancel();
    super.dispose();
  }

  Future<void> _refreshMarketPrices() async {
    ref.invalidate(marketPricesProvider);
    try {
      await ref.read(marketPricesProvider.future);
    } catch (error, stackTrace) {
      debugPrint('Market data refresh failed: $error\n$stackTrace');
    }
  }

  @override
  Widget build(BuildContext context) {
    final filter = ref.watch(marketFilterProvider);
    final prices = ref.watch(marketPricesProvider);
    final s = ref.watch(appStringsProvider);

    return Scaffold(
      appBar: AppBar(
        title: Text(s.mktTitle),
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh, color: Colors.white),
            onPressed: _refreshMarketPrices,
          ),
        ],
      ),
      body: Column(
        children: [
          // Live bar
          Container(
            color: AppColors.primary,
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 6),
            child: Row(
              children: [
                const Icon(Icons.circle, size: 8, color: Colors.white70),
                const SizedBox(width: 6),
                Text(
                  'LATEST AVAILABLE MARKET DATA',
                  style: const TextStyle(
                    color: Colors.white,
                    fontSize: 12,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ],
            ),
          ),
          // Commodity chips
          Container(
            color: Colors.white,
            padding: const EdgeInsets.fromLTRB(12, 10, 12, 0),
            child: SingleChildScrollView(
              scrollDirection: Axis.horizontal,
              child: Row(
                children: MarketCatalog.commodities.map((c) {
                  final sel = c == filter.commodity;
                  return Padding(
                    padding: const EdgeInsets.only(right: 6, bottom: 10),
                    child: GestureDetector(
                      onTap: () {
                        ref.read(marketFilterProvider.notifier).state = filter
                            .copyWith(commodity: c);
                      },
                      child: AnimatedContainer(
                        duration: const Duration(milliseconds: 200),
                        padding: const EdgeInsets.symmetric(
                          horizontal: 14,
                          vertical: 6,
                        ),
                        decoration: BoxDecoration(
                          color: sel ? AppColors.primary : AppColors.background,
                          borderRadius: BorderRadius.circular(20),
                          border: Border.all(
                            color: sel
                                ? AppColors.primary
                                : Colors.grey.shade300,
                          ),
                        ),
                        child: Text(
                          localCropName(c, s.lang),
                          style: TextStyle(
                            fontSize: 12,
                            fontWeight: sel
                                ? FontWeight.w700
                                : FontWeight.normal,
                            color: sel ? Colors.white : AppColors.textPrimary,
                          ),
                        ),
                      ),
                    ),
                  );
                }).toList(),
              ),
            ),
          ),
          // State picker
          Container(
            color: Colors.white,
            padding: const EdgeInsets.fromLTRB(12, 0, 12, 10),
            child: DropdownButtonFormField<String>(
              initialValue: filter.state,
              decoration: const InputDecoration(
                isDense: true,
                prefixIcon: Icon(Icons.map_outlined, size: 18),
                contentPadding: EdgeInsets.symmetric(
                  horizontal: 12,
                  vertical: 10,
                ),
              ),
              items: MarketCatalog.states
                  .map(
                    (st) => DropdownMenuItem(
                      value: st,
                      child: Text(
                        localCropName(st, s.lang),
                        style: const TextStyle(fontSize: 13),
                      ),
                    ),
                  )
                  .toList(),
              onChanged: (v) {
                ref.read(marketFilterProvider.notifier).state = filter.copyWith(
                  state: v,
                  clearDistrict: v != filter.state,
                );
              },
            ),
          ),
          if (filter.state != 'All States')
            Container(
              color: Colors.white,
              padding: const EdgeInsets.fromLTRB(12, 0, 12, 10),
              child: DropdownButtonFormField<String>(
                initialValue: filter.district ?? 'All Districts',
                decoration: const InputDecoration(
                  isDense: true,
                  prefixIcon: Icon(Icons.location_city_outlined, size: 18),
                  contentPadding: EdgeInsets.symmetric(
                    horizontal: 12,
                    vertical: 10,
                  ),
                ),
                items: [
                  'All Districts',
                  ...IndiaStatesDistricts.districtsFor(filter.state),
                ].map((district) => DropdownMenuItem(
                  value: district,
                  child: Text(district, style: const TextStyle(fontSize: 13)),
                )).toList(),
                onChanged: (district) {
                  ref.read(marketFilterProvider.notifier).state = filter.copyWith(
                    district: district,
                    clearDistrict: district == null || district == 'All Districts',
                  );
                },
              ),
            ),
          Expanded(
            child: prices.when(
              data: (list) {
                // Show the latest available record per market even when the
                // source has not published a new arrival today. A failed
                // refresh must not make the entire market screen disappear.
                return list.isEmpty
                    ? _EmptyState()
                    : RefreshIndicator(
                        color: AppColors.primary,
                        onRefresh: _refreshMarketPrices,
                        child: _buildSectionedList(context, ref, list, s),
                      );
              },
              loading: () => _ShimmerList(),
              error: (e, _) => _EmptyState(),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildSectionedList(
    BuildContext context,
    WidgetRef ref,
    List<MarketPrice> list,
    dynamic s,
  ) {
    final myDistrict = ref.watch(userDistrictProvider);
    final hasDistrict = myDistrict.trim().isNotEmpty;

    final mine = hasDistrict
        ? list
              .where(
                (p) => p.district.toLowerCase() == myDistrict.toLowerCase(),
              )
              .toList()
        : <MarketPrice>[];
    final others =
        (hasDistrict
                ? list.where(
                    (p) => p.district.toLowerCase() != myDistrict.toLowerCase(),
                  )
                : list)
            .toList()
          ..sort((a, b) => b.modalPrice.compareTo(a.modalPrice));

    final items = <Widget>[];
    var delay = 0;
    if (mine.isNotEmpty) {
      items.add(_SectionLabel('📍 $myDistrict — Your District'));
      for (final p in mine) {
        items.add(
          _PriceCard(price: p)
              .animate()
              .fadeIn(delay: Duration(milliseconds: 40 * delay++))
              .slideY(begin: 0.08),
        );
      }
      items.add(_SectionLabel('💰 Top Markets in Other Districts'));
    }
    for (final p in others) {
      items.add(
        _PriceCard(price: p)
            .animate()
            .fadeIn(delay: Duration(milliseconds: 40 * delay++))
            .slideY(begin: 0.08),
      );
    }

    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 16),
      children: items,
    );
  }
}

class _SectionLabel extends StatelessWidget {
  final String text;
  const _SectionLabel(this.text);

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.fromLTRB(2, 12, 2, 8),
    child: Text(
      text,
      style: const TextStyle(
        fontSize: 12,
        fontWeight: FontWeight.w700,
        color: AppColors.textSecondary,
        letterSpacing: .2,
      ),
    ),
  );
}

class _PriceCard extends ConsumerWidget {
  final MarketPrice price;
  const _PriceCard({required this.price});

  static const _emojis = {
    'Tomato': '🍅',
    'Onion': '🧅',
    'Potato': '🥔',
    'Wheat': '🌾',
    'Rice': '🌾',
    'Cotton': '🌿',
    'Chillies': '🌶️',
    'Soybean': '🫘',
    'Maize': '🌽',
    'Sugarcane': '🎋',
  };

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final s = ref.watch(appStringsProvider);
    final delta = price.deltaPercent;
    final isUp = price.isUp;
    final deltaColor = delta == null
        ? AppColors.textSecondary
        : isUp
        ? AppColors.priceUp
        : AppColors.priceDown;

    return Container(
      margin: const EdgeInsets.only(bottom: 10),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(14),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withValues(alpha: 0.05),
            blurRadius: 8,
            offset: const Offset(0, 2),
          ),
        ],
      ),
      child: Padding(
        padding: const EdgeInsets.all(14),
        child: Column(
          children: [
            Row(
              children: [
                Container(
                  width: 44,
                  height: 44,
                  decoration: BoxDecoration(
                    color: AppColors.primary.withValues(alpha: 0.08),
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: Center(
                    child: Text(
                      _emojis[price.commodity] ?? '🌱',
                      style: const TextStyle(fontSize: 22),
                    ),
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        localCropName(price.commodity, s.lang),
                        style: const TextStyle(
                          fontWeight: FontWeight.bold,
                          fontSize: 15,
                        ),
                      ),
                      Text(
                        '${localCity(price.market, s.lang)} · ${localCropName(price.state, s.lang)}',
                        style: const TextStyle(
                          color: AppColors.textSecondary,
                          fontSize: 11,
                        ),
                      ),
                      if (price.source == 'seed_data')
                        const Text(
                          'DEMO SAMPLE · HISTORICAL ESTIMATE (2024)',
                          style: TextStyle(
                            color: Colors.deepOrange,
                            fontSize: 9,
                            fontWeight: FontWeight.w600,
                          ),
                        ),
                      if (price.source == 'demo_data')
                        const Text(
                          'DEMO SAMPLE · NOT LIVE MARKET DATA',
                          style: TextStyle(
                            color: Colors.deepOrange,
                            fontSize: 9,
                            fontWeight: FontWeight.w600,
                          ),
                        ),
                    ],
                  ),
                ),
                Column(
                  crossAxisAlignment: CrossAxisAlignment.end,
                  children: [
                    Text(
                      '₹${price.modalPrice.toStringAsFixed(0)}',
                      style: TextStyle(
                        fontSize: 20,
                        fontWeight: FontWeight.bold,
                        color: deltaColor,
                      ),
                    ),
                    Text(
                      s.perQuintal,
                      style: const TextStyle(
                        fontSize: 9,
                        color: AppColors.textSecondary,
                      ),
                    ),
                  ],
                ),
              ],
            ),
            const SizedBox(height: 10),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
              decoration: BoxDecoration(
                color: AppColors.background,
                borderRadius: BorderRadius.circular(10),
              ),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  _MiniPrice(s.mktMin, price.minPrice, AppColors.priceDown),
                  _MiniPrice(s.mktModal, price.modalPrice, AppColors.primary),
                  _MiniPrice(s.mktMax, price.maxPrice, AppColors.priceUp),
                  if (delta != null) ...[
                    Icon(
                      isUp ? Icons.arrow_upward : Icons.arrow_downward,
                      size: 12,
                      color: deltaColor,
                    ),
                    const SizedBox(width: 2),
                    Text(
                      '${delta.abs().toStringAsFixed(1)}%',
                      style: TextStyle(
                        fontSize: 11,
                        color: deltaColor,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ],
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _MiniPrice extends StatelessWidget {
  final String label;
  final double value;
  final Color color;
  const _MiniPrice(this.label, this.value, this.color);

  @override
  Widget build(BuildContext context) => Column(
    children: [
      Text(
        label,
        style: const TextStyle(fontSize: 9, color: AppColors.textSecondary),
      ),
      Text(
        '₹${value.toStringAsFixed(0)}',
        style: TextStyle(
          fontSize: 12,
          fontWeight: FontWeight.w600,
          color: color,
        ),
      ),
    ],
  );
}

class _ShimmerList extends StatelessWidget {
  @override
  Widget build(BuildContext context) => ListView.builder(
    padding: const EdgeInsets.all(16),
    itemCount: 6,
    itemBuilder: (_, __) => Shimmer.fromColors(
      baseColor: Colors.grey.shade200,
      highlightColor: Colors.grey.shade100,
      child: Container(
        margin: const EdgeInsets.only(bottom: 10),
        height: 100,
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(14),
        ),
      ),
    ),
  );
}

class _EmptyState extends ConsumerWidget {
  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final s = ref.watch(appStringsProvider);
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(
            Icons.search_off,
            size: 64,
            color: AppColors.textSecondary.withValues(alpha: 0.4),
          ),
          const SizedBox(height: 12),
          Text(
            s.mktNoData,
            style: const TextStyle(
              color: AppColors.textSecondary,
              fontSize: 15,
            ),
          ),
        ],
      ),
    );
  }
}

