enum ProfitDecision { sellNow, hold7, hold14, insufficientData }

class ProfitAdvice {
  final ProfitDecision decision;
  final double currentPrice, projectedPrice, priceChangePct;
  final int? confidence;
  final String reason;
  final List<String> factors;
  final DateTime? sourceDate;
  final bool isEstimate;
  final int? historyDays;
  const ProfitAdvice({
    required this.decision,
    required this.currentPrice,
    required this.projectedPrice,
    required this.priceChangePct,
    required this.confidence,
    required this.reason,
    required this.factors,
    this.sourceDate,
    this.isEstimate = false,
    this.historyDays,
  });
}

class DemandResult {
  final String commodity, demandLevel, trend;
  final double demandIndex;
  final int peakDays;
  final List<double> weeklyDemand;
  final List<RegionDemand> regions;
  final DateTime? sourceDate;
  final bool isEstimate;
  final int? historyDays;
  const DemandResult({
    required this.commodity,
    required this.demandLevel,
    required this.demandIndex,
    required this.trend,
    required this.peakDays,
    required this.weeklyDemand,
    required this.regions,
    this.sourceDate,
    this.isEstimate = false,
    this.historyDays,
  });
}

class RegionDemand {
  final String region;
  final double demand;
  const RegionDemand(this.region, this.demand);
}

class CropRecoResult {
  final String name, emoji, description, duration, waterReq;
  final double matchScore;
  const CropRecoResult({
    required this.name,
    required this.emoji,
    required this.matchScore,
    required this.description,
    required this.duration,
    required this.waterReq,
  });
}

class VoiceResponse {
  final String intent, answer;
  const VoiceResponse({required this.intent, required this.answer});
}

class WeatherData {
  final int temperature, humidity;
  final String description, icon;
  const WeatherData({
    required this.temperature,
    required this.humidity,
    required this.description,
    required this.icon,
  });
}
