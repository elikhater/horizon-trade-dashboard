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
    id: json['id'] ?? '',
    countryName: json['countryName'] ?? '',
    countryIso3: json['countryIso3'] ?? '',
    commodityCode: json['commodityCode'] ?? '',
    commodityDescription: json['commodityDescription'] ?? '',
    // Safely force numeric types to double regardless of incoming layout
    importChangePercent: (json['importChangePercent'] as num?)?.toDouble() ?? 0.0,
    exportChangePercent: (json['exportChangePercent'] as num?)?.toDouble() ?? 0.0,
    netImpactUsd: (json['netImpactUsd'] as num?)?.toDouble() ?? 0.0,
    crisisHook: json['crisisHook'] ?? '',
    category: json['category'] ?? 'Normal',
    timestamp: json['timestamp'] != null ? DateTime.parse(json['timestamp']) : DateTime.now(),
  );
}
}