import 'package:flutter/material.dart';
import 'screens/dashboard_screen.dart';

void main() {
  runApp(const ProjectHorizonApp());
}

class ProjectHorizonApp extends StatelessWidget {
  const ProjectHorizonApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Project Horizon',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        brightness: Brightness.dark,
        primaryColor: const Color(0xFF2196F3), // Data Blue Accent
        scaffoldBackgroundColor: const Color(0xFF121212), // Deep Matte Gray
        cardTheme: const CardThemeData( // Changed from CardTheme to CardThemeData
          color: Color(0xFF1E1E1E),
          elevation: 2,
        ),
        useMaterial3: true,
      ),
      home: const DashboardScreen(),
    );
  }
}