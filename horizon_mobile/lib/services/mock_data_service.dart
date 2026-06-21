import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/trade_anomaly.dart';

class MockDataService {
  static const String _apiUrl = 'http://localhost:8000/api/anomalies';

  static Future<List<TradeAnomaly>> getLiveAnomalies() async {
    try {
        final response = await http.get(Uri.parse(_apiUrl))
            .timeout(const Duration(seconds: 4));

        if (response.statusCode == 200) {
          final List<dynamic> jsonList = json.decode(response.body);
          // Standard dynamic map iteration across all returned entries
          return jsonList.map((json) => TradeAnomaly.fromJson(json)).toList();
        } else {
          throw Exception('Backend API error status code: ${response.statusCode}');
        }
    } catch (e) {
      print('Network loop backup activated. Reason: $e');
      // If backend completely drops out, return a 2-country local backup state
      return [
        TradeAnomaly(
          id: 'fallback-001',
          countryName: 'Australia (Local Cache)',
          countryIso3: 'AUS',
          commodityCode: '85',
          commodityDescription: 'Electrical Machinery (Pipeline Standby)',
          importChangePercent: 200.00,
          exportChangePercent: -84.55,
          netImpactUsd: -2680000000.00,
          crisisHook: 'Local fallback engine running: Raw elements surging inside Australia while outgoing vectors drop.',
          timestamp: DateTime.now(),
          category: 'Crisis',
        )
      ];
    }
  }
}