import 'package:flutter/material.dart';

import 'support_section.dart';

void main() {
  runApp(const AdventistBookletApp());
}

class AdventistBookletApp extends StatelessWidget {
  const AdventistBookletApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Adventist Booklet',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true,
      ),
      home: Scaffold(
        appBar: AppBar(title: const Text('Adventist Booklet')),
        body: SafeArea(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(24),
            child: buildSupportSection(
              onLaunchFailure: (uri) {
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(
                    content: Text('Could not open $uri'),
                  ),
                );
              },
            ),
          ),
        ),
      ),
    );
  }
}
