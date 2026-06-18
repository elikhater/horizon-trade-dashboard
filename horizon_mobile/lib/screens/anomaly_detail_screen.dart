import 'package:flutter/material.dart';
import '../models/trade_anomaly.dart';

class AnomalyDetailScreen extends StatelessWidget {
  final TradeAnomaly anomaly;

  const AnomalyDetailScreen({super.key, required this.anomaly});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('${anomaly.countryIso3} Analytical Review'),
        backgroundColor: const Color(0xFF1E1E1E),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Country Info Card Block
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Row(
                  children: [
                    Icon(Icons.public, size: 40, color: Theme.of(context).primaryColor),
                    const SizedBox(width: 16),
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(anomaly.countryName, style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
                        Text('Macro Commodity Core Profile: Code ${anomaly.commodityCode}', style: const TextStyle(color: Colors.grey)),
                      ],
                    )
                  ],
                ),
              ),
            ),
            const SizedBox(height: 16),

            // AUTOMATED INTEL ALERT
            const Text('AUTOMATED INTEL ALERT', style: TextStyle(color: Colors.grey, fontWeight: FontWeight.bold, fontSize: 12)),
            const SizedBox(height: 4),
            Text(
              anomaly.crisisHook, 
              style: const TextStyle(
                fontSize: 15, 
                fontStyle: FontStyle.italic, 
                height: 1.4, 
                color: Colors.white70 // Fixed from white90 to white70
              )
            ),
            const Divider(color: Colors.white24, height: 32),

            // Simulated Trend Chart Wireframe Wrapper
            const Text('HISTORICAL VOLATILITY SEQUENCE', style: TextStyle(color: Colors.grey, fontWeight: FontWeight.bold, fontSize: 12)),
            const SizedBox(height: 8),
            Container(
              height: 180,
              width: double.infinity,
              decoration: BoxDecoration(color: const Color(0xFF1E1E1E), borderRadius: BorderRadius.circular(8)),
              child: const Center(
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Icon(Icons.analytics, color: Colors.blueAccent, size: 36),
                    SizedBox(height: 8),
                    Text('[ Simulated Structural Flow Volatility Sequence ]', style: TextStyle(color: Colors.grey, fontSize: 12)),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 24),

            // Comprehensive Metrics Grid Data Frame
            const Text('HARMONIZED METRIC VALUES', style: TextStyle(color: Colors.grey, fontWeight: FontWeight.bold, fontSize: 12)),
            const SizedBox(height: 8),
            Table(
              border: TableBorder.all(color: Colors.white10),
              children: [
                TableRow(children: [
                  const Padding(padding: EdgeInsets.all(12), child: Text('Net Liquidity Impact', style: TextStyle(color: Colors.grey))),
                  Padding(padding: const EdgeInsets.all(12), child: Text('\$${anomaly.netImpactUsd.toStringAsFixed(2)} USD', style: TextStyle(color: anomaly.netImpactUsd < 0 ? Colors.redAccent : Colors.greenAccent, fontWeight: FontWeight.bold))),
                ]),
                TableRow(children: [
                  const Padding(padding: EdgeInsets.all(12), child: Text('Category Engine Vector', style: TextStyle(color: Colors.grey))),
                  Padding(padding: const EdgeInsets.all(12), child: Text(anomaly.category, style: const TextStyle(fontWeight: FontWeight.bold))),
                ]),
              ],
            )
          ],
        ),
      ),
    );
  }
}