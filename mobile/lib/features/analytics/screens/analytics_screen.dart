import 'package:fl_chart/fl_chart.dart';
import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../../core/constants/app_colors.dart';
import '../../../services/providers.dart';
import '../../market/models/market_price.dart';

String _canonicalCropName(String value) {
  final key = value.toLowerCase().replaceAll(RegExp(r'[^a-z]'), '');
  return switch (key) {
    'tomato' || 'tomatoes' => 'Tomato',
    'onion' || 'onions' => 'Onion',
    'potato' || 'potatoes' => 'Potato',
    'wheat' => 'Wheat',
    'rice' => 'Rice',
    'cotton' => 'Cotton',
    'chilli' || 'chillies' || 'chili' || 'chilis' => 'Chillies',
    'soybean' || 'soyabean' || 'soyabeans' || 'soybeans' => 'Soybean',
    'maize' => 'Maize',
    'sugarcane' => 'Sugarcane',
    _ => value.trim(),
  };
}

class AnalyticsScreen extends ConsumerStatefulWidget {
  const AnalyticsScreen({super.key});

  @override
  ConsumerState<AnalyticsScreen> createState() => _AnalyticsScreenState();
}

class _AnalyticsScreenState extends ConsumerState<AnalyticsScreen>
    with SingleTickerProviderStateMixin {
  late TabController _tabCtrl;

  @override
  void initState() {
    super.initState();
    _tabCtrl = TabController(length: 4, vsync: this);
  }

  @override
  void dispose() {
    _tabCtrl.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Analytics'),
        bottom: TabBar(
          controller: _tabCtrl,
          indicatorColor: Colors.white,
          labelColor: Colors.white,
          unselectedLabelColor: Colors.white70,
          labelStyle: const TextStyle(
            fontSize: 12,
            fontWeight: FontWeight.w600,
          ),
          tabs: const [
            Tab(text: 'Prices'),
            Tab(text: 'Prices by Crop'),
            Tab(text: 'Market Share'),
            Tab(text: 'Compare'),
          ],
        ),
      ),
      body: TabBarView(
        controller: _tabCtrl,
        children: const [
          _PriceTrendTab(),
          _AveragePricesTab(),
          _MarketShareTab(),
          _CompareCropsTab(),
        ],
      ),
    );
  }
}

class _PriceTrendTab extends ConsumerWidget {
  const _PriceTrendTab();

  static const _crops = [
    'Tomato',
    'Onion',
    'Potato',
    'Wheat',
    'Rice',
    'Cotton',
    'Chillies',
    'Soybean',
    'Maize',
    'Sugarcane',
  ];
  static const _colors = [
    AppColors.primary,
    AppColors.secondary,
    AppColors.accent,
    Color(0xFF7B1FA2),
    Color(0xFFE65100),
    Color(0xFF00838F),
    Color(0xFF5D4037),
    Color(0xFF3949AB),
    Color(0xFF00897B),
    Color(0xFFC2185B),
  ];

  List<FlSpot> _toSpots(PriceHistory history, DateTime origin) => history.points
      .map(
        (point) =>
            FlSpot(point.key.difference(origin).inDays.toDouble(), point.value),
      )
      .toList();

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final histories = _crops
        .map((c) => ref.watch(priceHistoryProvider(c)))
        .toList();
    final failed = histories.every((h) => h.hasError);
    final loaded = histories.every((h) => h.hasValue || h.hasError);
    final availableIndexes = loaded
        ? List.generate(
            _crops.length,
            (i) => i,
          ).where((i) => (histories[i].value?.values ?? []).isNotEmpty).toList()
        : <int>[];
    final allDates = availableIndexes
        .expand((i) => histories[i].value!.points.map((point) => point.key))
        .toList();
    final origin = allDates.isEmpty
        ? DateTime.now()
        : allDates.reduce((a, b) => a.isBefore(b) ? a : b);
    final end = allDates.isEmpty
        ? origin
        : allDates.reduce((a, b) => a.isAfter(b) ? a : b);
    final spanDays = end.difference(origin).inDays;
    final tickInterval = spanDays <= 4 ? 1.0 : (spanDays / 4).ceilToDouble();

    return SingleChildScrollView(
      padding: const EdgeInsets.all(16),
      child: Column(
        children: [
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text(
                    'Price Trend',
                    style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                  ),
                  const SizedBox(height: 4),
                  const Text(
                    'India-wide mean modal prices · last 30 reported dates. Each crop averages available markets, varieties and grades; dates may differ.',
                    style: TextStyle(
                      color: AppColors.textSecondary,
                      fontSize: 12,
                    ),
                  ),
                  if (histories.any((h) => h.hasError) &&
                      availableIndexes.isNotEmpty)
                    const Padding(
                      padding: EdgeInsets.only(top: 4),
                      child: Text(
                        'Unavailable crop histories are omitted from this chart.',
                        style: TextStyle(
                          fontSize: 11,
                          color: AppColors.textSecondary,
                        ),
                      ),
                    ),
                  const SizedBox(height: 16),
                  SizedBox(
                    height: 220,
                    child: failed
                        ? _HistoryErrorState(
                            onRetry: () {
                              for (final crop in _crops) {
                                ref.invalidate(priceHistoryProvider(crop));
                              }
                            },
                          )
                        : !loaded
                        ? const Center(child: CircularProgressIndicator())
                        : availableIndexes.isEmpty
                        ? const Center(
                            child: Text(
                              'No recent price history is available for these crops.',
                              textAlign: TextAlign.center,
                              style: TextStyle(color: AppColors.textSecondary),
                            ),
                          )
                        : availableIndexes.every(
                            (i) => histories[i].value!.values.length < 2,
                          )
                        ? _SinglePricesCard(
                            entries: availableIndexes
                                .map(
                                  (i) => (
                                    _crops[i],
                                    histories[i].value!.values.last,
                                  ),
                                )
                                .toList(),
                          )
                        : LineChart(
                            LineChartData(
                              gridData: FlGridData(
                                show: true,
                                drawVerticalLine: false,
                                getDrawingHorizontalLine: (_) => const FlLine(
                                  color: Color(0xFFEEEEEE),
                                  strokeWidth: 1,
                                ),
                              ),
                              titlesData: FlTitlesData(
                                bottomTitles: AxisTitles(
                                  sideTitles: SideTitles(
                                    showTitles: true,
                                    interval: tickInterval,
                                    getTitlesWidget: (v, _) {
                                      final date = origin.add(
                                        Duration(days: v.round()),
                                      );
                                      return Text(
                                        '${date.month}/${date.day}',
                                        style: const TextStyle(
                                          fontSize: 9,
                                          color: AppColors.textSecondary,
                                        ),
                                      );
                                    },
                                  ),
                                ),
                                leftTitles: AxisTitles(
                                  sideTitles: SideTitles(
                                    showTitles: true,
                                    reservedSize: 55,
                                    getTitlesWidget: (v, _) => Text(
                                      '₹${v.toInt()}',
                                      style: const TextStyle(
                                        fontSize: 9,
                                        color: AppColors.textSecondary,
                                      ),
                                    ),
                                  ),
                                ),
                                topTitles: const AxisTitles(
                                  sideTitles: SideTitles(showTitles: false),
                                ),
                                rightTitles: const AxisTitles(
                                  sideTitles: SideTitles(showTitles: false),
                                ),
                              ),
                              borderData: FlBorderData(show: false),
                              minX: 0,
                              maxX: spanDays == 0 ? 1 : spanDays.toDouble(),
                              lineBarsData: availableIndexes
                                  .map(
                                    (i) => LineChartBarData(
                                      spots: _toSpots(
                                        histories[i].value!,
                                        origin,
                                      ),
                                      color: _colors[i],
                                      barWidth: 2.5,
                                      isCurved: true,
                                      dotData: const FlDotData(show: true),
                                    ),
                                  )
                                  .toList(),
                            ),
                          ),
                  ),
                  const SizedBox(height: 8),
                  Wrap(
                    alignment: WrapAlignment.center,
                    spacing: 14,
                    runSpacing: 6,
                    children: availableIndexes
                        .map(
                          (i) => Padding(
                            padding: EdgeInsets.zero,
                            child: _Legend(_colors[i], _crops[i]),
                          ),
                        )
                        .toList(),
                  ),
                ],
              ),
            ),
          ).animate().fadeIn().slideY(begin: 0.1),
          const SizedBox(height: 16),
          const _SummaryCards(),
        ],
      ),
    );
  }
}

class _AveragePricesTab extends ConsumerWidget {
  const _AveragePricesTab();

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final prices = ref.watch(analyticsMarketPricesProvider);
    return prices.when(
      loading: () => const Center(child: CircularProgressIndicator()),
      error: (_, __) => Center(
        child: IconButton(
          tooltip: 'Refresh market prices',
          onPressed: () => ref.invalidate(analyticsMarketPricesProvider),
          icon: const Icon(Icons.refresh),
        ),
      ),
      data: (rows) {
        final byCrop = <String, List<MarketPrice>>{};
        for (final row in rows) {
          (byCrop[_canonicalCropName(row.commodity)] ??= []).add(row);
        }
        final entries = byCrop.entries.toList()
          ..sort((a, b) => a.key.compareTo(b.key));
        if (entries.isEmpty) {
          return const Center(
            child: Text(
              'No recent market prices are available for analytics.',
              style: TextStyle(color: AppColors.textSecondary),
            ),
          );
        }
        return ListView(
          padding: const EdgeInsets.all(16),
          children: [
            const Card(
              child: Padding(
                padding: EdgeInsets.all(16),
                child: Text(
                  'Mean modal quote by crop across the latest loaded market series (up to 5,000). Varieties and grades can contribute separate quotes.',
                  style: TextStyle(color: AppColors.textSecondary),
                ),
              ),
            ),
            ...entries.map((entry) {
              final values = entry.value.map((p) => p.modalPrice).toList();
              final average = values.reduce((a, b) => a + b) / values.length;
              final low = values.reduce((a, b) => a < b ? a : b);
              final high = values.reduce((a, b) => a > b ? a : b);
              return Card(
                child: ListTile(
                  title: Text(entry.key),
                  subtitle: Text(
                    '${entry.value.length} latest quotes · ₹${low.toStringAsFixed(0)}–₹${high.toStringAsFixed(0)} / quintal',
                  ),
                  trailing: Text(
                    '₹${average.toStringAsFixed(0)}',
                    style: const TextStyle(fontWeight: FontWeight.bold),
                  ),
                ),
              );
            }),
          ],
        );
      },
    );
  }
}

class _MarketShareTab extends ConsumerWidget {
  const _MarketShareTab();

  static const _palette = [
    AppColors.primary,
    AppColors.secondary,
    AppColors.accent,
    Color(0xFF7B1FA2),
    Color(0xFFE65100),
    Color(0xFF00838F),
    Color(0xFF5D4037),
  ];

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final pricesAsync = ref.watch(analyticsMarketPricesProvider);

    return SingleChildScrollView(
      padding: const EdgeInsets.all(16),
      child: Card(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            children: [
              const Text(
                'Commodity Market Share',
                style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
              ),
              const Text(
                'Share of distinct crop–market pairs with reports in the last 3 days (sample capped at 5,000)',
                style: TextStyle(color: AppColors.textSecondary, fontSize: 11),
              ),
              const SizedBox(height: 20),
              pricesAsync
                  .when(
                    loading: () => const SizedBox(
                      height: 260,
                      child: Center(child: CircularProgressIndicator()),
                    ),
                    error: (_, __) => const SizedBox(
                      height: 260,
                      child: Center(child: Text('Unable to load market data')),
                    ),
                    data: (prices) {
                      if (prices.isEmpty) {
                        return const Center(
                          child: Text('No market data available'),
                        );
                      }
                      final marketsByCrop = <String, Set<String>>{};
                      for (final p in prices) {
                        (marketsByCrop[_canonicalCropName(p.commodity)] ??=
                                <String>{})
                            .add(
                              '${p.state.toLowerCase()}|${p.district.toLowerCase()}|${p.market.toLowerCase()}',
                            );
                      }
                      final counts = marketsByCrop.map(
                        (crop, markets) => MapEntry(crop, markets.length),
                      );
                      final sorted = counts.entries.toList()
                        ..sort((a, b) => b.value.compareTo(a.value));
                      final total = counts.values.fold<int>(
                        0,
                        (sum, n) => sum + n,
                      );
                      final top = sorted.take(5).toList();
                      final otherCount = sorted
                          .skip(5)
                          .fold<int>(0, (s, e) => s + e.value);

                      final sections = <PieChartSectionData>[];
                      final legendEntries = <MapEntry<String, int>>[...top];
                      for (var i = 0; i < top.length; i++) {
                        sections.add(
                          PieChartSectionData(
                            value: top[i].value.toDouble(),
                            color: _palette[i % _palette.length],
                            title: '',
                            radius: 70,
                          ),
                        );
                      }
                      if (otherCount > 0) {
                        legendEntries.add(MapEntry('Other crops', otherCount));
                        sections.add(
                          PieChartSectionData(
                            value: otherCount.toDouble(),
                            color: _palette[top.length % _palette.length],
                            title: '',
                            radius: 70,
                          ),
                        );
                      }

                      return Column(
                        children: [
                          SizedBox(
                            height: 230,
                            child: PieChart(
                              PieChartData(
                                sections: sections,
                                sectionsSpace: 3,
                                centerSpaceRadius: 50,
                                startDegreeOffset: -90,
                              ),
                            ),
                          ),
                          const SizedBox(height: 12),
                          ...legendEntries.asMap().entries.map((entry) {
                            final index = entry.key;
                            final crop = entry.value;
                            final percentage = crop.value / total * 100;
                            return Padding(
                              padding: const EdgeInsets.symmetric(vertical: 5),
                              child: Row(
                                children: [
                                  Container(
                                    width: 12,
                                    height: 12,
                                    decoration: BoxDecoration(
                                      color: _palette[index % _palette.length],
                                      shape: BoxShape.circle,
                                    ),
                                  ),
                                  const SizedBox(width: 10),
                                  Expanded(child: Text(crop.key)),
                                  Text(
                                    '${percentage.toStringAsFixed(1)}%  ·  ${crop.value} markets',
                                    style: const TextStyle(
                                      color: AppColors.textSecondary,
                                      fontSize: 12,
                                    ),
                                  ),
                                ],
                              ),
                            );
                          }),
                        ],
                      );
                    },
                  )
                  .animate()
                  .fadeIn(duration: 250.ms),
            ],
          ),
        ),
      ),
    );
  }
}

class _CompareCropsTab extends ConsumerWidget {
  const _CompareCropsTab();
  static const _crops = [
    'Tomato',
    'Onion',
    'Potato',
    'Wheat',
    'Rice',
    'Cotton',
    'Chillies',
    'Soybean',
    'Maize',
    'Sugarcane',
  ];

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final histories = _crops
        .map((c) => ref.watch(priceHistoryProvider(c)))
        .toList();
    final failed = histories.every((h) => h.hasError);
    final loaded = histories.every((h) => h.hasValue || h.hasError);
    final availableIndexes = loaded
        ? List.generate(
            _crops.length,
            (i) => i,
          ).where((i) => (histories[i].value?.values ?? []).isNotEmpty).toList()
        : <int>[];

    return SingleChildScrollView(
      padding: const EdgeInsets.all(16),
      child: Column(
        children: [
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text(
                    'Price Comparison',
                    style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                  ),
                  const SizedBox(height: 4),
                  const Text(
                    'India-wide mean modal prices (₹/quintal); each crop averages available markets, varieties and grades. Latest dates may differ.',
                    style: TextStyle(
                      color: AppColors.textSecondary,
                      fontSize: 12,
                    ),
                  ),
                  if (histories.any((h) => h.hasError) &&
                      availableIndexes.isNotEmpty)
                    const Padding(
                      padding: EdgeInsets.only(top: 4),
                      child: Text(
                        'Unavailable crop histories are omitted. Each crop’s previous and latest bars may use different report dates.',
                        style: TextStyle(
                          fontSize: 11,
                          color: AppColors.textSecondary,
                        ),
                      ),
                    ),
                  const SizedBox(height: 16),
                  SizedBox(
                    height: 220,
                    child: failed
                        ? _HistoryErrorState(
                            onRetry: () {
                              for (final crop in _crops) {
                                ref.invalidate(priceHistoryProvider(crop));
                              }
                            },
                          )
                        : !loaded
                        ? const Center(child: CircularProgressIndicator())
                        : availableIndexes.isEmpty
                        ? const Center(
                            child: Text(
                              'No recent price history is available for comparison.',
                              textAlign: TextAlign.center,
                              style: TextStyle(color: AppColors.textSecondary),
                            ),
                          )
                        : availableIndexes.every(
                            (i) => histories[i].value!.values.length < 2,
                          )
                        ? _SinglePricesCard(
                            entries: availableIndexes
                                .map(
                                  (i) => (
                                    _crops[i],
                                    histories[i].value!.values.last,
                                  ),
                                )
                                .toList(),
                          )
                        : Builder(
                            builder: (context) {
                              final current = <double>[];
                              final previous = <double>[];
                              for (final i in availableIndexes) {
                                final v = histories[i].value!;
                                previous.add(
                                  v.values.length > 1
                                      ? v.values[v.values.length - 2]
                                      : double.nan,
                                );
                                current.add(v.values.last);
                              }
                              return BarChart(
                                BarChartData(
                                  barGroups: availableIndexes
                                      .asMap()
                                      .entries
                                      .map(
                                        (e) => BarChartGroupData(
                                          x: e.key,
                                          barsSpace: 4,
                                          barRods: [
                                            BarChartRodData(
                                              toY: current[e.key],
                                              color: AppColors.primary,
                                              width: 16,
                                              borderRadius:
                                                  const BorderRadius.vertical(
                                                    top: Radius.circular(4),
                                                  ),
                                            ),
                                            if (previous[e.key].isFinite)
                                              BarChartRodData(
                                                toY: previous[e.key],
                                                color: AppColors.primaryLight
                                                    .withOpacity(0.5),
                                                width: 16,
                                                borderRadius:
                                                    const BorderRadius.vertical(
                                                      top: Radius.circular(4),
                                                    ),
                                              ),
                                          ],
                                        ),
                                      )
                                      .toList(),
                                  gridData: FlGridData(
                                    show: true,
                                    drawVerticalLine: false,
                                    getDrawingHorizontalLine: (_) =>
                                        const FlLine(
                                          color: Color(0xFFEEEEEE),
                                          strokeWidth: 1,
                                        ),
                                  ),
                                  titlesData: FlTitlesData(
                                    bottomTitles: AxisTitles(
                                      sideTitles: SideTitles(
                                        showTitles: true,
                                        getTitlesWidget: (v, _) {
                                          final index = v.toInt();
                                          if (index < 0 ||
                                              index >=
                                                  availableIndexes.length) {
                                            return const SizedBox.shrink();
                                          }
                                          return Text(
                                            _crops[availableIndexes[index]],
                                            style: const TextStyle(
                                              fontSize: 10,
                                              color: AppColors.textSecondary,
                                            ),
                                          );
                                        },
                                      ),
                                    ),
                                    leftTitles: AxisTitles(
                                      sideTitles: SideTitles(
                                        showTitles: true,
                                        reservedSize: 55,
                                        getTitlesWidget: (v, _) => Text(
                                          '₹${v.toInt()}',
                                          style: const TextStyle(
                                            fontSize: 9,
                                            color: AppColors.textSecondary,
                                          ),
                                        ),
                                      ),
                                    ),
                                    topTitles: const AxisTitles(
                                      sideTitles: SideTitles(showTitles: false),
                                    ),
                                    rightTitles: const AxisTitles(
                                      sideTitles: SideTitles(showTitles: false),
                                    ),
                                  ),
                                  borderData: FlBorderData(show: false),
                                ),
                              );
                            },
                          ),
                  ),
                  const SizedBox(height: 8),
                  Row(
                    children: [
                      _Legend(AppColors.primary, 'Latest observation'),
                      if (histories.any(
                        (h) => (h.value?.values.length ?? 0) > 1,
                      )) ...[
                        const SizedBox(width: 16),
                        _Legend(
                          AppColors.primaryLight.withOpacity(0.5),
                          'Previous observation',
                        ),
                      ],
                    ],
                  ),
                ],
              ),
            ),
          ).animate().fadeIn().slideY(begin: 0.1),
        ],
      ),
    );
  }
}

class _SummaryCards extends ConsumerWidget {
  const _SummaryCards();

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final pricesAsync = ref.watch(analyticsMarketPricesProvider);

    return pricesAsync.when(
      loading: () => const SizedBox(
        height: 100,
        child: Center(child: CircularProgressIndicator()),
      ),
      error: (_, __) => const SizedBox.shrink(),
      data: (List<MarketPrice> prices) {
        if (prices.isEmpty) return const SizedBox.shrink();

        final byCommodity = <String, List<double>>{};
        final markets = <String>{};
        DateTime? latestObservation;
        for (final p in prices) {
          byCommodity
              .putIfAbsent(_canonicalCropName(p.commodity), () => [])
              .add(p.modalPrice);
          markets.add(
            '${p.state.toLowerCase()}|${p.district.toLowerCase()}|${p.market.toLowerCase()}',
          );
          if (latestObservation == null || p.date.isAfter(latestObservation)) {
            latestObservation = p.date;
          }
        }
        final avgByCommodity = byCommodity.map(
          (k, v) => MapEntry(k, v.reduce((a, b) => a + b) / v.length),
        );
        final bestCrop = avgByCommodity.entries
            .reduce((a, b) => a.value > b.value ? a : b)
            .key;
        return LayoutBuilder(
          builder: (context, constraints) {
            final columns = constraints.maxWidth >= 900 ? 4 : 2;
            final cardWidth =
                (constraints.maxWidth - (columns - 1) * 12) / columns;
            return Wrap(
              spacing: 12,
              runSpacing: 12,
              children: [
                SizedBox(
                  width: cardWidth,
                  height: 92,
                  child: _StatCard(
                    'Highest Mean Quote',
                    bestCrop,
                    Icons.trending_up,
                    AppColors.priceUp,
                  ),
                ),
                SizedBox(
                  width: cardWidth,
                  height: 92,
                  child: _StatCard(
                    'Latest observation',
                    latestObservation == null
                        ? '—'
                        : '${latestObservation.day}/${latestObservation.month}',
                    Icons.calendar_today,
                    AppColors.primary,
                  ),
                ),
                SizedBox(
                  width: cardWidth,
                  height: 92,
                  child: _StatCard(
                    'Markets',
                    '${markets.length} Active',
                    Icons.store,
                    AppColors.secondary,
                  ),
                ),
                SizedBox(
                  width: cardWidth,
                  height: 92,
                  child: _StatCard(
                    'Commodities',
                    '${byCommodity.length} Tracked',
                    Icons.eco,
                    AppColors.accent,
                  ),
                ),
              ],
            );
          },
        );
      },
    );
  }
}

class _StatCard extends StatelessWidget {
  final String label;
  final String value;
  final IconData icon;
  final Color color;
  const _StatCard(this.label, this.value, this.icon, this.color);

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Row(
          children: [
            Container(
              padding: const EdgeInsets.all(8),
              decoration: BoxDecoration(
                color: color.withOpacity(0.1),
                borderRadius: BorderRadius.circular(8),
              ),
              child: Icon(icon, color: color, size: 20),
            ),
            const SizedBox(width: 10),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  Text(
                    label,
                    style: const TextStyle(
                      fontSize: 10,
                      color: AppColors.textSecondary,
                    ),
                  ),
                  Text(
                    value,
                    style: const TextStyle(
                      fontSize: 14,
                      fontWeight: FontWeight.bold,
                    ),
                    overflow: TextOverflow.ellipsis,
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _Legend extends StatelessWidget {
  final Color color;
  final String label;
  const _Legend(this.color, this.label);

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Container(width: 12, height: 4, color: color),
        const SizedBox(width: 4),
        Text(
          label,
          style: const TextStyle(fontSize: 10, color: AppColors.textSecondary),
        ),
      ],
    );
  }
}

class _HistoryErrorState extends StatelessWidget {
  final VoidCallback onRetry;
  const _HistoryErrorState({required this.onRetry});

  @override
  Widget build(BuildContext context) => Center(
    child: IconButton(
      tooltip: 'Refresh prices',
      onPressed: onRetry,
      icon: const Icon(Icons.refresh),
    ),
  );
}

class _SinglePricesCard extends StatelessWidget {
  final List<(String, double)> entries;
  const _SinglePricesCard({required this.entries});

  @override
  Widget build(BuildContext context) => Column(
    mainAxisAlignment: MainAxisAlignment.center,
    children: entries
        .map(
          (entry) => Padding(
            padding: const EdgeInsets.symmetric(vertical: 5),
            child: Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(entry.$1),
                Text(
                  '₹${entry.$2.toStringAsFixed(0)} / quintal',
                  style: const TextStyle(
                    color: AppColors.primary,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ],
            ),
          ),
        )
        .toList(),
  );
}
