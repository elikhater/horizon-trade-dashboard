import 'package:flutter/material.dart';
import '../services/mock_data_service.dart';
import '../widgets/anomaly_card.dart';
import '../models/trade_anomaly.dart';

class DashboardScreen extends StatefulWidget {
  const DashboardScreen({super.key});

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  String selectedFilter = 'All';
  late Future<List<TradeAnomaly>> anomalyFuture;

  @override
  void initState() {
    super.initState();
    anomalyFuture = MockDataService.getLiveAnomalies(); // Initialize stream load vector
  }

  void refreshData() {
    setState(() {
      anomalyFuture = MockDataService.getLiveAnomalies();
    });
  }

  @override
  Widget build(BuildContext context) {
    final filterCategories = ['All', 'Crisis', 'Surge'];

    return Scaffold(
      appBar: AppBar(
        title: const Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('PROJECT HORIZON', style: TextStyle(fontWeight: FontWeight.w900, letterSpacing: 1.2, fontSize: 18)),
            Text('Live Database Connected Pipeline', style: TextStyle(color: Colors.grey, fontSize: 12)),
          ],
        ),
        backgroundColor: const Color(0xFF1E1E1E),
        elevation: 0,
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh, color: Colors.white70),
            onPressed: refreshData, // Pull live queries again
          )
        ],
      ),
      body: FutureBuilder<List<TradeAnomaly>>(
        future: anomalyFuture,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(child: CircularProgressIndicator()); // Premium loader
          } else if (snapshot.hasError) {
            return const Center(child: Text('Data pipeline pipeline structural sync fault.'));
          } else if (!snapshot.hasData || snapshot.data!.isEmpty) {
            return const Center(child: Text('No active trade anomalies found inside database views.'));
          }

          final allAnomalies = snapshot.data!;
          final filteredAnomalies = selectedFilter == 'All'
              ? allAnomalies
              : allAnomalies.where((a) => a.category == selectedFilter).toList();

          return Column(
            children: [
              Container(
                padding: const EdgeInsets.symmetric(vertical: 12, horizontal: 16),
                height: 64,
                child: ListView.builder(
                  scrollDirection: Axis.horizontal,
                  itemCount: filterCategories.length,
                  itemBuilder: (context, index) {
                    final category = filterCategories[index];
                    final isSelected = selectedFilter == category;
                    return Padding(
                      padding: const EdgeInsets.only(right: 8.0),
                      child: ChoiceChip(
                        label: Text(category),
                        selected: isSelected,
                        onSelected: (bool selected) {
                          setState(() {
                            if (selected) selectedFilter = category;
                          });
                        },
                        selectedColor: Theme.of(context).primaryColor.withOpacity(0.3),
                        labelStyle: TextStyle(
                          color: isSelected ? Theme.of(context).primaryColor : Colors.white70,
                          fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
                        ),
                      ),
                    );
                  },
                ),
              ),
              Expanded(
                child: filteredAnomalies.isEmpty
                    ? const Center(child: Text('No anomalies logged under this vector.'))
                    : ListView.builder(
                        padding: const EdgeInsets.only(bottom: 16),
                        itemCount: filteredAnomalies.length,
                        itemBuilder: (context, index) {
                          return AnomalyCard(anomaly: filteredAnomalies[index]);
                        },
                      ),
              ),
            ],
          );
        },
      ),
    );
  }
}