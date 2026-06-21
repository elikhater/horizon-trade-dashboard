import 'package:flutter/material.dart';
import '../services/anomaly_provider.dart';
import '../widgets/anomaly_card.dart';

class DashboardScreen extends StatefulWidget {
  final AnomalyProvider provider;

  const DashboardScreen({super.key, required this.provider});

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  String selectedFilter = 'All';
  final List<String> filterCategories = ['All', 'Crisis', 'Surge'];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('PROJECT HORIZON', style: TextStyle(fontWeight: FontWeight.w900, letterSpacing: 1.2, fontSize: 18)),
            Text('State-Cached Feed Channel', style: TextStyle(color: Colors.grey, fontSize: 12)),
          ],
        ),
        backgroundColor: const Color(0xFF1E1E1E),
        elevation: 0,
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh, color: Colors.white70),
            onPressed: () => widget.provider.fetchLiveFeed(), // Pull background metrics seamlessly
          )
        ],
      ),
      body: _buildBodyState(),
    );
  }

  Widget _buildBodyState() {
    // Branch UI layouts purely based on current model cache statuses
    switch (widget.provider.status) {
      case AnomalyStateStatus.loading:
        return const Center(child: CircularProgressIndicator());
      case AnomalyStateStatus.error:
        return Center(child: Text('Data pipeline fault: ${widget.provider.errorMessage}'));
      case AnomalyStateStatus.success:
      default:
        final allAnomalies = widget.provider.anomalies;
        final filteredAnomalies = selectedFilter == 'All'
            ? allAnomalies
            : allAnomalies.where((a) => a.category == selectedFilter).toList();

        return Column(
          children: [
            // Category choice chip slider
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
    }
  }
}