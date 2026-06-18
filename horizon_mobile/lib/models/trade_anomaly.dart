class TradeAnomaly {
  final String id;
  final String countryName;
  final String countryIso3;
  final String commodityCode;
  final String commodityDescription;
  final double importChangePercent;
  final double exportChangePercent;
  final double netImpactUsd;
  final String crisisHook;
  final DateTime timestamp;
  final String category; // 'Surge', 'Plummet', or 'Crisis'

  TradeAnomaly({
    required this.id,
    required this.countryName,
    required this.countryIso3,
    required this.commodityCode,
    required this.commodityDescription,
    required this.importChangePercent,
    required this.exportChangePercent,
    required this.netImpactUsd,
    required this.crisisHook,
    required this.timestamp,
    required this.category,
  });

  factory TradeAnomaly.fromJson(Map<String, dynamic> json) {
    return TradeAnomaly(
      id: json['id'] as String,
      countryName: json['country_name'] as String,
      countryIso3: json['country_iso3'] as String,
      commodityCode: json['commodity_code'] as String,
      commodityDescription: json['commodity_description'] as String,
      importChangePercent: (json['import_change_percent'] as num).toDouble(),
      exportChangePercent: (json['export_change_percent'] as num).toDouble(),
      netImpactUsd: (json['net_impact_usd'] as num).toDouble(),
      crisisHook: json['crisis_hook'] as String,
      timestamp: DateTime.parse(json['timestamp'] as String),
      category: json['category'] as String,
    );
  }
}