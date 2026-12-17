class MarketPrice {
  final String id;
  final String commodity;
  final String variety;
  final String grade;
  final String market;
  final String state;
  final String district;
  final double minPrice;
  final double maxPrice;
  final double modalPrice;
  final String unit;
  final DateTime date;
  final String source;
  final double? previousModalPrice;

  const MarketPrice({
    required this.id,
    required this.commodity,
    this.variety = '',
    this.grade = '',
    required this.market,
    required this.state,
    this.district = '',
    required this.minPrice,
    required this.maxPrice,
    required this.modalPrice,
    required this.unit,
    required this.date,
    required this.source,
    this.previousModalPrice,
  });

  double? get deltaPercent {
    if (previousModalPrice == null || previousModalPrice == 0) return null;
    return (modalPrice - previousModalPrice!) / previousModalPrice! * 100;
  }

  bool get isUp => (deltaPercent ?? 0) > 0;
}

class MarketCatalog {
  static List<String> get commodities => [
    'All',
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
  static List<String> get states => [
    'All States',
    'Maharashtra',
    'Uttar Pradesh',
    'Punjab',
    'Karnataka',
    'Andhra Pradesh',
    'Tamil Nadu',
    'Kerala',
    'West Bengal',
    'Gujarat',
  ];
}
