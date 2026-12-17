class BuyerListing {
  final String id;
  final String buyerId;
  final String buyerName;
  final String commodity;
  final double? quantityNeeded;
  final double? priceOffered;
  final String? state;
  final String? district;
  final String? description;
  final DateTime createdAt;
  final bool isSample;

  const BuyerListing({
    required this.id,
    required this.buyerId,
    required this.buyerName,
    required this.commodity,
    this.quantityNeeded,
    this.priceOffered,
    this.state,
    this.district,
    this.description,
    this.isSample = false,
    required this.createdAt,
  });

}
