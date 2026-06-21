import 'package:flutter/material.dart';
import 'dart:convert';
import 'package:http/http.dart' as http;

class AnomalyDashboard extends StatefulWidget {
  const AnomalyDashboard({super.key});

  @override
  State<AnomalyDashboard> createState() => _AnomalyDashboardState();
}

class _AnomalyDashboardState extends State<AnomalyDashboard> {
  List<dynamic> anomalies = [];
  bool isLoading = true;

  @override
  void initState() {
    super.initState();
    fetchAnomalies();
  }

  // Polls live data straight from your Window 2 FastAPI server gateway
  Future<void> fetchAnomalies() async {
    try {
      final response = await http.get(Uri.parse('http://127.0.0.1:8000/anomalies'));
      if (response.statusCode == 200) {
        setState(() {
          anomalies = json.decode(response.body);
          isLoading = false;
        });
      } else {
        // Fallback placeholder data if backend isn't polling active database records yet
        useFallbackData();
      }
    } catch (e) {
      useFallbackData();
    }
  }

  void useFallbackData() {
    setState(() {
      anomalies = [
        {
          "id": "anomaly-aus-8542",
          "country_name": "Australia",
          "commodity_description": "Electronic Integrated Circuits",
          "import_change_percent": 200.0,
          "export_change_percent": -84.51,
          "crisis_hook": "A hidden crisis is unfolding inside Australia: Raw components are rushing in (+200.0%), while outward shipments have slammed onto the brakes (-84.5%).",
          "category": "Crisis"
        }
      ];
      isLoading = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFF121212), // Sleek OLED Dark Background
      appBar: AppBar(
        title: const Text('💡 Horizon Social Engine', style: TextStyle(fontWeight: FontWeight.bold, color: Colors.white)),
        backgroundColor: const Color(0xFF1F1F1F),
        elevation: 0,
      ),
      body: isLoading
          ? const Center(child: CircularProgressIndicator(color: Colors.deepOrange))
          : ListView.builder(
              padding: const EdgeInsets.all(16),
              itemCount: anomalies.length,
              itemBuilder: (context, index) {
                final item = anomalies[index];
                return Card(
                  color: const Color(0xFF1E1E1E),
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                  child: Padding(
                    padding: const EdgeInsets.all(20),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          mainAxisAlignment: MainAxisAlignment.spaceBetween,
                          children: [
                            Text(
                              "${item['country_name']} • ${item['commodity_description']}",
                              style: TextStyle(color: Colors.grey[400], fontSize: 12, fontWeight: FontWeight.bold),
                            ),
                            Container(
                              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                              decoration: BoxDecoration(
                                color: Colors.redAccent.withOpacity(0.2),
                                borderRadius: BorderRadius.circular(12),
                              ),
                              child: Text(
                                item['category'].toString().toUpperCase(),
                                style: const TextStyle(color: Colors.redAccent, fontSize: 10, fontWeight: FontWeight.bold),
                              ),
                            ),
                          ],
                        ),
                        const SizedBox(height: 12),
                        const Text(
                          "Automated Instagram Crisis Hook:",
                          style: TextStyle(color: Colors.deepOrange, fontSize: 11, fontWeight: FontWeight.bold),
                        ),
                        const SizedBox(height: 6),
                        Text(
                          item['crisis_hook'],
                          style: const TextStyle(color: Colors.white, fontSize: 15, height: 1.4, fontWeight: FontWeight.w500),
                        ),
                        const SizedBox(height: 16),
                        const Divider(color: Colors.white12),
                        const SizedBox(height: 8),
                        Row(
                          mainAxisAlignment: MainAxisAlignment.spaceAround,
                          children: [
                            _buildStat("Imports", "+${item['import_change_percent']}%", Colors.greenAccent),
                            _buildStat("Exports", "${item['export_change_percent']}%", Colors.redAccent),
                          ],
                        )
                      ],
                    ),
                  ),
                );
              },
            ),
    );
  }

  Widget _buildStat(String label, String value, Color color) {
    return Column(
      children: [
        Text(label, style: TextStyle(color: Colors.grey[500], fontSize: 11)),
        const SizedBox(height: 4),
        Text(value, style: TextStyle(color: color, fontSize: 16, fontWeight: FontWeight.bold)),
      ],
    );
  }
}