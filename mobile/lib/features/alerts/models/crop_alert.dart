enum AlertType {
  priceTarget,
  priceBelowTarget,
  priceRise,
  priceDrop,
  priceSpike,
  demandHigh,
  newBuyer,
  weather,
}

class CropAlert {
  final String id;
  final AlertType type;
  final String commodity;
  final String message;
  final bool isRead;
  final bool isActive;
  final DateTime createdAt;
  final double? targetPrice;
  final DateTime? triggeredAt;

  const CropAlert({
    required this.id,
    required this.type,
    required this.commodity,
    required this.message,
    required this.isRead,
    required this.isActive,
    required this.createdAt,
    this.targetPrice,
    this.triggeredAt,
  });

}
