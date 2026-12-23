import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

class QuarterlyReader extends StatefulWidget {
  const QuarterlyReader({super.key});

  @override
  State<QuarterlyReader> createState() => _QuarterlyReaderState();
}

class _QuarterlyReaderState extends State<QuarterlyReader> {
  String _language = 'en';
  String _audience = 'adults';
  late Future<QuarterlyPlan> _plan;

  @override
  void initState() {
    super.initState();
    _plan = _loadPlan();
  }

  Future<QuarterlyPlan> _loadPlan() async {
    final json = await rootBundle.loadString('assets/lessons/q1-2027.json');
    final decoded = jsonDecode(json);
    if (decoded is! Map<String, dynamic>) {
      throw const FormatException('Quarterly lessons must be a JSON object.');
    }
    return QuarterlyPlan.fromJson(decoded);
  }

  @override
  Widget build(BuildContext context) {
    final labels = _readerLabels[_language]!;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        DropdownButtonFormField<String>(
          value: _language,
          decoration: InputDecoration(labelText: labels['language']),
          items: const [
            DropdownMenuItem(value: 'en', child: Text('English')),
            DropdownMenuItem(value: 'sw', child: Text('Kiswahili')),
          ],
          onChanged: (language) {
            if (language == null) return;
            setState(() => _language = language);
          },
        ),
        const SizedBox(height: 8),
        DropdownButtonFormField<String>(
          value: _audience,
          decoration: InputDecoration(labelText: labels['audience']),
          items: [
            DropdownMenuItem(
              value: 'adults',
              child: Text(labels['adults']!),
            ),
            DropdownMenuItem(
              value: 'youth',
              child: Text(labels['youth']!),
            ),
            DropdownMenuItem(
              value: 'children',
              child: Text(labels['children']!),
            ),
          ],
          onChanged: (audience) {
            if (audience == null) return;
            setState(() => _audience = audience);
          },
        ),
        const SizedBox(height: 8),
        Text(labels['nandiPending']!),
        const SizedBox(height: 16),
        FutureBuilder<QuarterlyPlan>(
          future: _plan,
          builder: (context, snapshot) {
            if (snapshot.connectionState != ConnectionState.done) {
              return const Center(child: CircularProgressIndicator());
            }
            if (snapshot.hasError) {
              return Text(
                'Could not load quarterly lessons: ${snapshot.error}',
                style: TextStyle(color: Theme.of(context).colorScheme.error),
              );
            }
            final plan = snapshot.data;
            if (plan == null) {
              return const Text('Quarterly lessons are unavailable.');
            }

            final track = plan.tracks[_audience]!;
            final prompts = track.weeks[_language]!;
            return Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text(
                  plan.title[_language]!,
                  style: Theme.of(context).textTheme.titleLarge,
                ),
                Text(
                  '${plan.year} Q${plan.quarter} · ${track.label[_language]}',
                  style: Theme.of(context).textTheme.titleMedium,
                ),
                const SizedBox(height: 8),
                for (var index = 0; index < plan.readingSchedule.length; index++)
                  _buildWeek(
                    context,
                    plan.readingSchedule[index],
                    prompts[index],
                    labels,
                  ),
              ],
            );
          },
        ),
      ],
    );
  }

  Widget _buildWeek(
    BuildContext context,
    QuarterlyReadingWeek week,
    QuarterlyLessonPrompt prompt,
    Map<String, String> labels,
  ) {
    return ExpansionTile(
      tilePadding: EdgeInsets.zero,
      title: Text(
        '${labels['week']} ${week.number}: ${week.title[_language]}',
      ),
      subtitle: Text(week.date),
      children: [
        Align(
          alignment: Alignment.centerLeft,
          child: Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: Text(
              '${labels['readings']}: ${week.readings[_language]!.join(', ')}',
              style: Theme.of(context).textTheme.bodyMedium,
            ),
          ),
        ),
        _detail(labels['reflection']!, prompt.reflection),
        _detail(labels['activity']!, prompt.activity),
      ],
    );
  }

  Widget _detail(String label, String value) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 8),
      child: Align(
        alignment: Alignment.centerLeft,
        child: Text('$label: $value'),
      ),
    );
  }
}

const Map<String, Map<String, String>> _readerLabels = {
  'en': {
    'language': 'Language',
    'audience': 'Age group',
    'adults': 'Adults',
    'youth': 'Youth',
    'children': 'Children',
    'nandiPending': 'Nandi (niq) lessons are awaiting an authorized translation.',
    'week': 'Week',
    'readings': 'Readings',
    'reflection': 'Reflect',
    'activity': 'Practice',
  },
  'sw': {
    'language': 'Lugha',
    'audience': 'Kundi la umri',
    'adults': 'Watu wazima',
    'youth': 'Vijana',
    'children': 'Watoto',
    'nandiPending': 'Masomo ya Nandi (niq) yanasubiri tafsiri iliyoidhinishwa.',
    'week': 'Wiki',
    'readings': 'Usomaji',
    'reflection': 'Tafakari',
    'activity': 'Tenda',
  },
};

class QuarterlyPlan {
  const QuarterlyPlan({
    required this.year,
    required this.quarter,
    required this.title,
    required this.readingSchedule,
    required this.tracks,
  });

  final int year;
  final int quarter;
  final Map<String, String> title;
  final List<QuarterlyReadingWeek> readingSchedule;
  final Map<String, QuarterlyTrack> tracks;

  factory QuarterlyPlan.fromJson(Map<String, dynamic> json) {
    final rawTracks = _jsonObject(json['tracks'], 'tracks');
    return QuarterlyPlan(
      year: _jsonInt(json['year'], 'year'),
      quarter: _jsonInt(json['quarter'], 'quarter'),
      title: _localized(json['title'], 'title'),
      readingSchedule: _jsonList(json['reading_schedule'], 'reading_schedule')
          .map(
            (item) => QuarterlyReadingWeek.fromJson(
              _jsonObject(item, 'reading week'),
            ),
          )
          .toList(growable: false),
      tracks: {
        for (final audience in ['adults', 'youth', 'children'])
          audience: QuarterlyTrack.fromJson(
            _jsonObject(rawTracks[audience], 'tracks.$audience'),
          ),
      },
    );
  }
}

class QuarterlyReadingWeek {
  const QuarterlyReadingWeek({
    required this.number,
    required this.date,
    required this.title,
    required this.readings,
  });

  final int number;
  final String date;
  final Map<String, String> title;
  final Map<String, List<String>> readings;

  factory QuarterlyReadingWeek.fromJson(Map<String, dynamic> json) {
    final rawReadings = _jsonObject(json['readings'], 'readings');
    return QuarterlyReadingWeek(
      number: _jsonInt(json['week'], 'week'),
      date: _jsonString(json['date'], 'date'),
      title: _localized(json['title'], 'week.title'),
      readings: {
        for (final language in ['en', 'sw'])
          language: _jsonList(rawReadings[language], 'readings.$language')
              .map((item) => _jsonString(item, 'reading'))
              .toList(growable: false),
      },
    );
  }
}

class QuarterlyTrack {
  const QuarterlyTrack({required this.label, required this.weeks});

  final Map<String, String> label;
  final Map<String, List<QuarterlyLessonPrompt>> weeks;

  factory QuarterlyTrack.fromJson(Map<String, dynamic> json) {
    final rawWeeks = _jsonObject(json['weeks'], 'track.weeks');
    return QuarterlyTrack(
      label: _localized(json['label'], 'track.label'),
      weeks: {
        for (final language in ['en', 'sw'])
          language: _jsonList(rawWeeks[language], 'track.weeks.$language')
              .map(
                (item) => QuarterlyLessonPrompt.fromJson(
                  _jsonObject(item, 'lesson prompt'),
                ),
              )
              .toList(growable: false),
      },
    );
  }
}

class QuarterlyLessonPrompt {
  const QuarterlyLessonPrompt({
    required this.reflection,
    required this.activity,
  });

  final String reflection;
  final String activity;

  factory QuarterlyLessonPrompt.fromJson(Map<String, dynamic> json) {
    return QuarterlyLessonPrompt(
      reflection: _jsonString(json['reflection'], 'reflection'),
      activity: _jsonString(json['activity'], 'activity'),
    );
  }
}

Map<String, dynamic> _jsonObject(Object? value, String field) {
  if (value is Map<String, dynamic>) return value;
  throw FormatException('$field must be an object.');
}

List<dynamic> _jsonList(Object? value, String field) {
  if (value is List<dynamic>) return value;
  throw FormatException('$field must be a list.');
}

Map<String, String> _localized(Object? value, String field) {
  final json = _jsonObject(value, field);
  return {
    for (final language in ['en', 'sw'])
      language: _jsonString(json[language], '$field.$language'),
  };
}

String _jsonString(Object? value, String field) {
  if (value is String && value.isNotEmpty) return value;
  throw FormatException('$field must be a non-empty string.');
}

int _jsonInt(Object? value, String field) {
  if (value is int && value > 0) return value;
  throw FormatException('$field must be a positive integer.');
}
