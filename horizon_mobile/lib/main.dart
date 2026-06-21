import 'package:flutter/material.dart';
import 'views/anomaly_dashboard.dart';

void main() {
  runApp(const HorizonApp());
}

class HorizonApp extends StatelessWidget {
  const HorizonApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Horizon Social Portal',
      debugShowCheckedModeBanner: false,
      theme: ThemeData.dark(),
      home: const AnomalyDashboard(),
    );
  }
}