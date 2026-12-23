import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

class DevotionalReader extends StatefulWidget {
  const DevotionalReader({super.key});

  @override
  State<DevotionalReader> createState() => _DevotionalReaderState();
}

class _DevotionalReaderState extends State<DevotionalReader> {
  String _language = 'en';
  DateTime _selectedDate = DateTime.now();
  late Future<DevotionalYear> _devotionalYear;

  @override
  void initState() {
    super.initState();
    _devotionalYear = _loadDevotionalYear();
  }

  Future<DevotionalYear> _loadDevotionalYear() async {
    final json = await rootBundle.loadString('assets/devotionals/2027.json');
    final decoded = jsonDecode(json);
    if (decoded is! Map<String, dynamic>) {
      throw const FormatException('Devotional data must be a JSON object.');
    }
    return DevotionalYear.fromJson(decoded);
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<DevotionalYear>(
      future: _devotionalYear,
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return Text(
            'Could not load devotional: ${snapshot.error}',
            style: TextStyle(color: Theme.of(context).colorScheme.error),
          );
        }
        final year = snapshot.data;
        if (year == null || year.days.isEmpty) {
          return const Text('Daily devotionals are unavailable.');
        }

        final currentDay = year.dayFor(_selectedDate);
        final dayIndex = year.days.indexOf(currentDay);
        final labels = _readerLabels[_language]!;
        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              year.title[_language]!,
              style: Theme.of(context).textTheme.titleLarge,
            ),
            Row(
              children: [
                Expanded(
                  child: DropdownButtonFormField<String>(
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
                ),
                const SizedBox(width: 8),
                IconButton(
                  tooltip: labels['chooseDate'],
                  onPressed: () async {
                    final date = await showDatePicker(
                      context: context,
                      initialDate: currentDay.date,
                      firstDate: year.days.first.date,
                      lastDate: year.days.last.date,
                    );
                    if (date != null) {
                      setState(() => _selectedDate = date);
                    }
                  },
                  icon: const Icon(Icons.calendar_month),
                ),
              ],
            ),
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Text(
                      currentDay.date.toIso8601String().substring(0, 10),
                      style: Theme.of(context).textTheme.labelLarge,
                    ),
                    const SizedBox(height: 8),
                    Text(
                      currentDay.heading[_language]!,
                      style: Theme.of(context).textTheme.titleMedium,
                    ),
                    const SizedBox(height: 12),
                    Text(
                      '${labels['reading']}: ${currentDay.reading[_language]}',
                      style: const TextStyle(fontWeight: FontWeight.bold),
                    ),
                    const SizedBox(height: 12),
                    Text(currentDay.explanation[_language]!),
                    const SizedBox(height: 12),
                    Text(
                      '${labels['reflect']}: ${currentDay.reflection[_language]}',
                    ),
                    const SizedBox(height: 12),
                    Text(
                      '${labels['prayer']}: ${currentDay.prayer[_language]}',
                    ),
                  ],
                ),
              ),
            ),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                TextButton.icon(
                  onPressed: dayIndex > 0
                      ? () => setState(
                            () => _selectedDate =
                                year.days[dayIndex - 1].date,
                          )
                      : null,
                  icon: const Icon(Icons.chevron_left),
                  label: Text(labels['previous']!),
                ),
                TextButton.icon(
                  onPressed: dayIndex < year.days.length - 1
                      ? () => setState(
                            () => _selectedDate =
                                year.days[dayIndex + 1].date,
                          )
                      : null,
                  icon: const Icon(Icons.chevron_right),
                  label: Text(labels['next']!),
                ),
              ],
            ),
          ],
        );
      },
    );
  }
}

const Map<String, Map<String, String>> _readerLabels = {
  'en': {
    'language': 'Language',
    'chooseDate': 'Choose date',
    'reading': 'Bible reading',
    'reflect': 'Reflect',
    'prayer': 'Prayer',
    'previous': 'Previous day',
    'next': 'Next day',
  },
  'sw': {
    'language': 'Lugha',
    'chooseDate': 'Chagua tarehe',
    'reading': 'Usomaji wa Biblia',
    'reflect': 'Tafakari',
    'prayer': 'Maombi',
    'previous': 'Siku iliyotangulia',
    'next': 'Siku inayofuata',
  },
};

class DevotionalYear {
  const DevotionalYear({
    required this.year,
    required this.title,
    required this.days,
  });

  final int year;
  final Map<String, String> title;
  final List<DailyDevotional> days;

  DailyDevotional dayFor(DateTime requestedDate) {
    final date = DateTime(requestedDate.year, requestedDate.month, requestedDate.day);
    return days.firstWhere(
      (day) => !day.date.isBefore(date),
      orElse: () => days.last,
    );
  }

  factory DevotionalYear.fromJson(Map<String, dynamic> json) {
    return DevotionalYear(
      year: _jsonInt(json['year'], 'year'),
      title: _localized(json['title'], 'title'),
      days: _jsonList(json['days'], 'days')
          .map(
            (item) =>
                DailyDevotional.fromJson(_jsonObject(item, 'daily devotional')),
          )
          .toList(growable: false),
    );
  }
}

class DailyDevotional {
  const DailyDevotional({
    required this.date,
    required this.heading,
    required this.reading,
    required this.explanation,
    required this.reflection,
    required this.prayer,
  });

  final DateTime date;
  final Map<String, String> heading;
  final Map<String, String> reading;
  final Map<String, String> explanation;
  final Map<String, String> reflection;
  final Map<String, String> prayer;

  factory DailyDevotional.fromJson(Map<String, dynamic> json) {
    final rawDate = _jsonString(json['date'], 'date');
    final parsedDate = DateTime.tryParse(rawDate);
    if (parsedDate == null) throw const FormatException('Invalid devotional date.');
    return DailyDevotional(
      date: parsedDate,
      heading: _localized(json['heading'], 'heading'),
      reading: _localized(json['reading'], 'reading'),
      explanation: _localized(json['explanation'], 'explanation'),
      reflection: _localized(json['reflection'], 'reflection'),
      prayer: _localized(json['prayer'], 'prayer'),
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
