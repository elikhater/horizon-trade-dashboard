import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/trade_anomaly.dart';

class MockDataService {
  // Swapped to localhost to align with standard Flutter web development origins
  static const String _apiUrl = 'http://localhost:8000/api/anomalies';

  static Future<List<TradeAnomaly>> getLiveAnomalies() async {
    try {
        // Enforce a strict 4-second timeout so the app never loops infinitely
        final response = await http.get(Uri.parse(_apiUrl))
            .timeout(const Duration(seconds: 4));

        if (response.statusCode == 200) {
          final List<dynamic> jsonList = json.decode(response.body);
          return jsonList.map((json) => TradeAnomaly.fromJson(json)).toList();
        } else {
          throw Exception('Backend returned error status code');
        }
    } catch (e) {
      // If FastAPI is unreachable or blocks the request, fall back immediately to show the UI
      print('Network pipeline redirect to UI safety loop. Details: $e');
      return [
        TradeAnomaly(
          id: 'fallback-001',
          countryName: 'Australia',
          countryIso3: 'AUS',
          commodityCode: '85',
          commodityDescription: 'Electrical Machinery & Electronics Equipment (Pipeline Safe)',
          importChangePercent: 200.00,
          exportChangePercent: -84.55,
          netImpactUsd: -2680000000.00,
          crisisHook: 'A hidden crisis is unfolding inside Australia: Raw components are rushing in (+200%), while outward shipments have slammed onto the brakes (-84.55%).',
          timestamp: DateTime.now(),
          category: 'Crisis',
        )
      ];
    }
  }
}