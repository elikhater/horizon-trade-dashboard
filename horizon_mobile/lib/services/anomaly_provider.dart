import 'package:flutter/material.dart';
import '../models/trade_anomaly.dart';
import 'mock_data_service.dart';

enum AnomalyStateStatus { initial, loading, success, error }

class AnomalyProvider extends ChangeNotifier {
  List<TradeAnomaly> _anomalies = [];
  AnomalyStateStatus _status = AnomalyStateStatus.initial;
  String _errorMessage = '';

  // Getters to expose data safely to UI widgets without direct mutation rights
  List<TradeAnomaly> get anomalies => _anomalies;
  AnomalyStateStatus get status => _status;
  String get errorMessage => _errorMessage;

  // Live asynchronous worker to manage state transitions
  Future<void> fetchLiveFeed() async {
    _status = AnomalyStateStatus.loading;
    notifyListeners(); // Tells the UI to draw a loading spinner

    try {
      _anomalies = await MockDataService.getLiveAnomalies();
      _status = AnomalyStateStatus.success;
    } catch (e) {
      _errorMessage = e.toString();
      _status = AnomalyStateStatus.error;
    }
    notifyListeners(); // Tells the UI to safely bind data rows or show faults
  }
}