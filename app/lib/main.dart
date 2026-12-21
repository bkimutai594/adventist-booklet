import 'package:flutter/material.dart';

import 'donation_section.dart';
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
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text('Donate', style: Theme.of(context).textTheme.headlineSmall),
                const SizedBox(height: 16),
                const DonationSection(),
                const SizedBox(height: 32),
                Text(
                  'Support',
                  style: Theme.of(context).textTheme.headlineSmall,
                ),
                const SizedBox(height: 8),
                buildSupportSection(
                  onLaunchFailure: (uri) {
                    ScaffoldMessenger.of(context).showSnackBar(
                      SnackBar(
                        content: Text('Could not open $uri'),
                      ),
                    );
                  },
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
