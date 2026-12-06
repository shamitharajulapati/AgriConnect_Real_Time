class PriceForecastPoint {
  final DateTime date;
  final double price;
  final double lowerBound;
  final double upperBound;

  const PriceForecastPoint({
    required this.date,
    required this.price,
    required this.lowerBound,
    required this.upperBound,
  });
}

class PricePrediction {
  final String commodity;
  final String market;
  final List<PriceForecastPoint> points;
  final double? confidence;
  final String unit;
  final DateTime generatedAt;
  final DateTime? sourceDate;
  final bool isEstimate;
  final int? historyDays;
  final String? modelName;
  final double? backtestMapePct;
  final int? backtestObservations;
  final int? backtestHorizonDays;
  final bool? beatsPersistenceBaseline;
  final bool hasPredictionInterval;

  const PricePrediction({
    required this.commodity,
    required this.market,
    required this.points,
    this.confidence,
    required this.unit,
    required this.generatedAt,
    this.sourceDate,
    this.isEstimate = false,
    this.historyDays,
    this.modelName,
    this.backtestMapePct,
    this.backtestObservations,
    this.backtestHorizonDays,
    this.beatsPersistenceBaseline,
    this.hasPredictionInterval = true,
  });
}
