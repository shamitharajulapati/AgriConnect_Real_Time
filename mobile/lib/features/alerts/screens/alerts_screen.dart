import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../../core/constants/app_colors.dart';
import '../../../services/providers.dart';
import '../models/crop_alert.dart';
import '../../../core/l10n/crop_names.dart';

class AlertsScreen extends ConsumerWidget {
  const AlertsScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final alertsAsync = ref.watch(alertsProvider);
    final s = ref.watch(appStringsProvider);

    return Scaffold(
      appBar: AppBar(
        title: Text(s.alertsTitle),
        actions: [
          alertsAsync.whenOrNull(
                data: (_) => IconButton(
                  icon: const Icon(Icons.done_all, color: Colors.white),
                  onPressed: () async {
                    try {
                      await ref.read(alertsProvider.notifier).markAllRead();
                    } catch (error) {
                      if (context.mounted) {
                        ScaffoldMessenger.of(context).showSnackBar(
                          SnackBar(
                            content: Text('Could not update alerts: $error'),
                          ),
                        );
                      }
                    }
                  },
                ),
              ) ??
              const SizedBox(),
        ],
      ),
      body: alertsAsync.when(
        data: (alerts) => Column(
          children: [
            _StatsBar(alerts: alerts),
            Expanded(
              child: RefreshIndicator(
                color: AppColors.primary,
                onRefresh: () => ref.read(alertsProvider.notifier).refresh(),
                child: ListView.builder(
                  padding: const EdgeInsets.all(16),
                  itemCount: alerts.length + (alerts.isEmpty ? 2 : 1),
                  itemBuilder: (ctx, i) {
                    if (i == 0) {
                      return _AddAlertTile(
                        onTap: () => _showAddSheet(context, ref),
                      );
                    }
                    if (alerts.isEmpty) {
                      return const _EmptyAlertsState();
                    }
                    final alert = alerts[i - 1];
                    return Dismissible(
                      key: Key(alert.id),
                      direction: DismissDirection.endToStart,
                      confirmDismiss: (_) async {
                        try {
                          await ref
                              .read(alertsProvider.notifier)
                              .delete(alert.id);
                          return true;
                        } catch (error) {
                          if (context.mounted) {
                            ScaffoldMessenger.of(context).showSnackBar(
                              SnackBar(
                                content: Text('Could not delete alert: $error'),
                              ),
                            );
                          }
                          return false;
                        }
                      },
                      onDismissed: (_) => ref
                          .read(alertsProvider.notifier)
                          .removeDeleted(alert.id),
                      background: Container(
                        alignment: Alignment.centerRight,
                        padding: const EdgeInsets.only(right: 20),
                        margin: const EdgeInsets.only(bottom: 10),
                        decoration: BoxDecoration(
                          color: Colors.red.withValues(alpha: 0.1),
                          borderRadius: BorderRadius.circular(14),
                        ),
                        child: const Icon(
                          Icons.delete_outline,
                          color: Colors.red,
                        ),
                      ),
                      child:
                          _AlertCard(
                                alert: alert,
                                onTap: () async {
                                  try {
                                    await ref
                                        .read(alertsProvider.notifier)
                                        .markRead(alert.id);
                                  } catch (error) {
                                    if (context.mounted) {
                                      ScaffoldMessenger.of(
                                        context,
                                      ).showSnackBar(
                                        SnackBar(
                                          content: Text(
                                            'Could not mark alert read: $error',
                                          ),
                                        ),
                                      );
                                    }
                                  }
                                },
                              )
                              .animate()
                              .fadeIn(delay: Duration(milliseconds: 60 * i))
                              .slideX(begin: 0.08),
                    );
                  },
                ),
              ),
            ),
          ],
        ),
        loading: () => const Center(
          child: CircularProgressIndicator(color: AppColors.primary),
        ),
        error: (_, __) => Center(
          child: ElevatedButton(
            onPressed: () => ref.read(alertsProvider.notifier).refresh(),
            child: Text(s.retry),
          ),
        ),
      ),
    );
  }

  void _showAddSheet(BuildContext context, WidgetRef ref) {
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      useSafeArea: true,
      backgroundColor: Colors.transparent,
      builder: (_) => _AddAlertSheet(
        onAdd: (type, commodity, price) async {
          await ref
              .read(alertsProvider.notifier)
              .addAlerts(type, commodity, price);
          if (context.mounted) Navigator.pop(context);
        },
      ),
    );
  }
}

class _EmptyAlertsState extends StatelessWidget {
  const _EmptyAlertsState();

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 72),
    child: Column(
      children: [
        Icon(
          Icons.notifications_none_rounded,
          size: 56,
          color: AppColors.textSecondary.withValues(alpha: 0.45),
        ),
        const SizedBox(height: 12),
        const Text(
          'No price alerts yet',
          style: TextStyle(fontWeight: FontWeight.w600, fontSize: 16),
        ),
        const SizedBox(height: 6),
        const Text(
          'Create an alert to be notified when a selected crop price changes.',
          textAlign: TextAlign.center,
          style: TextStyle(color: AppColors.textSecondary, fontSize: 13),
        ),
      ],
    ),
  );
}

class _StatsBar extends ConsumerWidget {
  final List<CropAlert> alerts;
  const _StatsBar({required this.alerts});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final s = ref.watch(appStringsProvider);
    final unread = alerts.where((a) => !a.isRead).length;
    final active = alerts.where((a) => a.isActive).length;
    return Container(
      color: AppColors.primary,
      padding: const EdgeInsets.fromLTRB(16, 0, 16, 14),
      child: Row(
        children: [
          _Chip('$unread ${s.alertsUnread}', Icons.notifications_active),
          const SizedBox(width: 12),
          _Chip('$active ${s.alertsActive}', Icons.check_circle_outline),
        ],
      ),
    );
  }
}

class _Chip extends StatelessWidget {
  final String label;
  final IconData icon;
  const _Chip(this.label, this.icon);
  @override
  Widget build(BuildContext context) => Container(
    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
    decoration: BoxDecoration(
      color: Colors.white.withValues(alpha: 0.2),
      borderRadius: BorderRadius.circular(20),
    ),
    child: Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Icon(icon, color: Colors.white, size: 14),
        const SizedBox(width: 4),
        Text(
          label,
          style: const TextStyle(
            color: Colors.white,
            fontSize: 12,
            fontWeight: FontWeight.w600,
          ),
        ),
      ],
    ),
  );
}

class _AddAlertTile extends ConsumerWidget {
  final VoidCallback onTap;
  const _AddAlertTile({required this.onTap});
  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final s = ref.watch(appStringsProvider);
    return GestureDetector(
      onTap: onTap,
      child: Container(
        margin: const EdgeInsets.only(bottom: 12),
        padding: const EdgeInsets.all(14),
        decoration: BoxDecoration(
          border: Border.all(color: AppColors.primary, width: 1.5),
          borderRadius: BorderRadius.circular(14),
          color: AppColors.primary.withValues(alpha: 0.04),
        ),
        child: Row(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Icon(
              Icons.add_circle_outline,
              color: AppColors.primary,
              size: 20,
            ),
            const SizedBox(width: 8),
            Text(
              s.alertsCreate,
              style: const TextStyle(
                color: AppColors.primary,
                fontWeight: FontWeight.w600,
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _AlertCard extends ConsumerWidget {
  final CropAlert alert;
  final VoidCallback onTap;
  const _AlertCard({required this.alert, required this.onTap});

  static const _colors = {
    AlertType.priceSpike: AppColors.priceUp,
    AlertType.priceRise: AppColors.priceUp,
    AlertType.priceDrop: AppColors.priceDown,
    AlertType.priceTarget: AppColors.secondary,
    AlertType.priceBelowTarget: AppColors.priceDown,
    AlertType.demandHigh: AppColors.accent,
    AlertType.newBuyer: Color(0xFF7B1FA2),
    AlertType.weather: Color(0xFF0277BD),
  };
  static const _icons = {
    AlertType.priceSpike: Icons.trending_up,
    AlertType.priceRise: Icons.trending_up,
    AlertType.priceDrop: Icons.trending_down,
    AlertType.priceTarget: Icons.flag_rounded,
    AlertType.priceBelowTarget: Icons.south_east,
    AlertType.demandHigh: Icons.bar_chart,
    AlertType.newBuyer: Icons.person_add,
    AlertType.weather: Icons.cloud,
  };

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final s = ref.watch(appStringsProvider);
    final labels = {
      AlertType.priceSpike: s.alertsPriceSpike,
      AlertType.priceRise: 'Price rising',
      AlertType.priceDrop: 'Price falling',
      AlertType.priceTarget: s.alertsPriceTarget,
      AlertType.priceBelowTarget: 'Low price target',
      AlertType.demandHigh: s.alertsHighDemand,
      AlertType.newBuyer: s.alertsNewBuyer,
      AlertType.weather: s.dashWeather,
    };
    final color = _colors[alert.type]!;
    return GestureDetector(
      onTap: onTap,
      child: Container(
        margin: const EdgeInsets.only(bottom: 10),
        padding: const EdgeInsets.all(14),
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(14),
          border: Border.all(
            color: alert.isRead
                ? Colors.transparent
                : color.withValues(alpha: 0.35),
          ),
          boxShadow: [
            BoxShadow(
              color: Colors.black.withValues(alpha: 0.05),
              blurRadius: 6,
            ),
          ],
        ),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              width: 42,
              height: 42,
              decoration: BoxDecoration(
                color: color.withValues(alpha: 0.1),
                borderRadius: BorderRadius.circular(10),
              ),
              child: Icon(_icons[alert.type], color: color, size: 22),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      Container(
                        padding: const EdgeInsets.symmetric(
                          horizontal: 7,
                          vertical: 2,
                        ),
                        decoration: BoxDecoration(
                          color: color.withValues(alpha: 0.1),
                          borderRadius: BorderRadius.circular(8),
                        ),
                        child: Text(
                          labels[alert.type]!,
                          style: TextStyle(
                            fontSize: 10,
                            color: color,
                            fontWeight: FontWeight.w600,
                          ),
                        ),
                      ),
                      const Spacer(),
                      if (!alert.isRead)
                        Container(
                          width: 8,
                          height: 8,
                          decoration: BoxDecoration(
                            color: color,
                            shape: BoxShape.circle,
                          ),
                        ),
                    ],
                  ),
                  const SizedBox(height: 5),
                  Text(
                    localCropName(alert.commodity, s.lang),
                    style: const TextStyle(
                      fontWeight: FontWeight.bold,
                      fontSize: 13,
                    ),
                  ),
                  const SizedBox(height: 2),
                  Text(
                    alert.message.isNotEmpty
                        ? alert.message
                        : localAlertMessage(
                            alert.type.name,
                            alert.commodity,
                            s.lang,
                          ),
                    style: const TextStyle(
                      fontSize: 12,
                      color: AppColors.textSecondary,
                      height: 1.4,
                    ),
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

class _AddAlertSheet extends ConsumerStatefulWidget {
  final Future<void> Function(AlertType, List<String>, double?) onAdd;
  const _AddAlertSheet({required this.onAdd});
  @override
  ConsumerState<_AddAlertSheet> createState() => _AddAlertSheetState();
}

class _AddAlertSheetState extends ConsumerState<_AddAlertSheet> {
  static const _availableCrops = [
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
  final Set<String> _commodities = {};
  AlertType _type = AlertType.priceRise;
  final _priceCtrl = TextEditingController();
  bool _saving = false;
  bool _loadingCrops = true;

  @override
  void dispose() {
    _priceCtrl.dispose();
    super.dispose();
  }

  @override
  void initState() {
    super.initState();
    _loadFarmerCrops();
  }

  Future<void> _loadFarmerCrops() async {
    try {
      final profile = await ref.read(apiProvider).getProfile();
      final selected =
          (profile?['crops'] as List?)
              ?.map((crop) => _normalizeCrop(crop.toString()))
              .toSet() ??
          {};
      final matches = _availableCrops.where(
        (crop) => selected.contains(_normalizeCrop(crop)),
      );
      if (!mounted) return;
      setState(() {
        _commodities
          ..clear()
          ..addAll(matches.isEmpty ? const ['Tomato'] : matches);
        _loadingCrops = false;
      });
    } catch (_) {
      if (!mounted) return;
      setState(() {
        _commodities.add('Tomato');
        _loadingCrops = false;
      });
    }
  }

  String _normalizeCrop(String value) {
    final key = value.toLowerCase().replaceAll(RegExp(r'[^a-z]'), '');
    if (['chilli', 'chili', 'chilis'].contains(key)) return 'chillies';
    if (['soyabean', 'soyabeans', 'soybeans'].contains(key)) return 'soybean';
    if (key == 'tomatoes') return 'tomato';
    if (key == 'onions') return 'onion';
    if (key == 'potatoes') return 'potato';
    return key;
  }

  @override
  Widget build(BuildContext context) {
    final s = ref.watch(appStringsProvider);
    final bottomInset = MediaQuery.viewInsetsOf(context).bottom;
    final availableHeight = (MediaQuery.sizeOf(context).height - bottomInset)
        .clamp(0.0, double.infinity)
        .toDouble();
    return Padding(
      padding: EdgeInsets.only(bottom: bottomInset),
      child: ConstrainedBox(
        constraints: BoxConstraints(maxHeight: availableHeight),
        child: SingleChildScrollView(
          child: Container(
            decoration: const BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.vertical(top: Radius.circular(24)),
            ),
            padding: const EdgeInsets.only(
              bottom: 20,
              left: 20,
              right: 20,
              top: 20,
            ),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Center(
                  child: Container(
                    width: 40,
                    height: 4,
                    decoration: BoxDecoration(
                      color: Colors.grey.shade300,
                      borderRadius: BorderRadius.circular(2),
                    ),
                  ),
                ),
                const SizedBox(height: 16),
                Text(
                  s.alertsCreate,
                  style: const TextStyle(
                    fontSize: 20,
                    fontWeight: FontWeight.bold,
                  ),
                ),
                const SizedBox(height: 16),
                Text(
                  '${s.alertsCrop} — select one or more',
                  style: const TextStyle(fontWeight: FontWeight.w600),
                ),
                const SizedBox(height: 8),
                if (_loadingCrops)
                  const LinearProgressIndicator(minHeight: 2)
                else ...[
                  ConstrainedBox(
                    constraints: const BoxConstraints(maxHeight: 150),
                    child: SingleChildScrollView(
                      child: Wrap(
                        spacing: 6,
                        runSpacing: 2,
                        children: _availableCrops
                            .map(
                              (crop) => FilterChip(
                                label: Text(localCropName(crop, s.lang)),
                                selected: _commodities.contains(crop),
                                onSelected: (selected) => setState(() {
                                  if (selected) {
                                    _commodities.add(crop);
                                  } else {
                                    _commodities.remove(crop);
                                  }
                                }),
                              ),
                            )
                            .toList(),
                      ),
                    ),
                  ),
                  if (_commodities.isEmpty)
                    const Padding(
                      padding: EdgeInsets.only(top: 6),
                      child: Text(
                        'Select at least one crop to create an alert.',
                        style: TextStyle(
                          color: AppColors.priceDown,
                          fontSize: 12,
                        ),
                      ),
                    ),
                ],
                const SizedBox(height: 12),
                DropdownButtonFormField<AlertType>(
                  initialValue: _type,
                  decoration: InputDecoration(
                    labelText: s.alertsType,
                    prefixIcon: const Icon(Icons.notifications),
                  ),
                  items: const [
                    DropdownMenuItem(
                      value: AlertType.priceRise,
                      child: Text('When price rises by 10% or more'),
                    ),
                    DropdownMenuItem(
                      value: AlertType.priceDrop,
                      child: Text('When price falls by 10% or more'),
                    ),
                    DropdownMenuItem(
                      value: AlertType.priceTarget,
                      child: Text('When price reaches or exceeds a target'),
                    ),
                    DropdownMenuItem(
                      value: AlertType.priceBelowTarget,
                      child: Text('When price falls to or below a target'),
                    ),
                  ],
                  onChanged: (v) => setState(() => _type = v!),
                ),
                if (_type == AlertType.priceTarget ||
                    _type == AlertType.priceBelowTarget) ...[
                  const SizedBox(height: 12),
                  TextField(
                    controller: _priceCtrl,
                    keyboardType: TextInputType.number,
                    decoration: InputDecoration(
                      labelText: '${s.alertsTargetPrice} (₹${s.perQuintal})',
                      prefixText: '₹ ',
                      prefixIcon: const Icon(Icons.price_change),
                    ),
                  ),
                ],
                const SizedBox(height: 20),
                SizedBox(
                  width: double.infinity,
                  child: ElevatedButton(
                    onPressed: _saving || _loadingCrops || _commodities.isEmpty
                        ? null
                        : () async {
                            final target = double.tryParse(_priceCtrl.text);
                            if ((_type == AlertType.priceTarget ||
                                    _type == AlertType.priceBelowTarget) &&
                                (target == null || target <= 0)) {
                              ScaffoldMessenger.of(context).showSnackBar(
                                const SnackBar(
                                  content: Text(
                                    'Enter a target price greater than zero.',
                                  ),
                                ),
                              );
                              return;
                            }
                            setState(() => _saving = true);
                            try {
                              await widget.onAdd(
                                _type,
                                _commodities.toList(),
                                target,
                              );
                            } catch (error) {
                              if (!context.mounted) return;
                              setState(() => _saving = false);
                              final message = error.toString().contains('23514')
                                  ? 'The database is missing the latest alert settings. Apply the alerts database update, then try again.'
                                  : 'Could not save alert. Check your connection and try again.';
                              ScaffoldMessenger.of(
                                context,
                              ).showSnackBar(SnackBar(content: Text(message)));
                            }
                          },
                    child: _saving
                        ? const SizedBox(
                            height: 18,
                            width: 18,
                            child: CircularProgressIndicator(
                              color: Colors.white,
                              strokeWidth: 2,
                            ),
                          )
                        : Text(s.alertsCreate),
                  ),
                ),
                const SizedBox(height: 20),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
