import 'package:flutter/material.dart';

import 'bible_reader.dart';
import 'devotional_reader.dart';
import 'donation_section.dart';
import 'hymn_library.dart';
import 'prayer_reader.dart';
import 'quarterly_reader.dart';
import 'sermon_reader.dart';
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
                Text('Bible', style: Theme.of(context).textTheme.headlineSmall),
                const SizedBox(height: 12),
                const BibleReader(),
                const SizedBox(height: 24),
                Text(
                  'Quarterly Lessons',
                  style: Theme.of(context).textTheme.headlineSmall,
                ),
                const SizedBox(height: 12),
                const QuarterlyReader(),
                const SizedBox(height: 24),
                Text(
                  'Sabbath Sermons',
                  style: Theme.of(context).textTheme.headlineSmall,
                ),
                const SizedBox(height: 12),
                const SermonReader(),
                const SizedBox(height: 24),
                Text(
                  'Daily Devotional',
                  style: Theme.of(context).textTheme.headlineSmall,
                ),
                const SizedBox(height: 12),
                const DevotionalReader(),
                const SizedBox(height: 24),
                Text(
                  'Prayer Guide',
                  style: Theme.of(context).textTheme.headlineSmall,
                ),
                const SizedBox(height: 12),
                const PrayerReader(),
                const SizedBox(height: 24),
                Text('Hymns', style: Theme.of(context).textTheme.headlineSmall),
                const SizedBox(height: 12),
                HymnLibrary(
                  onOpenFailure: (uri) {
                    ScaffoldMessenger.of(context).showSnackBar(
                      SnackBar(content: Text('Could not open $uri')),
                    );
                  },
                ),
                const SizedBox(height: 24),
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
                const SizedBox(height: 24),
                const Center(child: Text('Developer: Brian Kimutai')),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
