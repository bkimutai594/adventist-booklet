import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

class SermonReader extends StatefulWidget {
  const SermonReader({super.key});

  @override
  State<SermonReader> createState() => _SermonReaderState();
}

class _SermonReaderState extends State<SermonReader> {
  String _language = 'en';
  late Future<SermonYear> _sermonYear;

  @override
  void initState() {
    super.initState();
    _sermonYear = _loadSermonYear();
  }

  Future<SermonYear> _loadSermonYear() async {
    final json = await rootBundle.loadString('assets/sermons/2027.json');
    final decoded = jsonDecode(json);
    if (decoded is! Map<String, dynamic>) {
      throw const FormatException('Sermon data must be a JSON object.');
    }
    return SermonYear.fromJson(decoded);
  }

  @override
  Widget build(BuildContext context) {
    final labels = _readerLabels[_language]!;
    return FutureBuilder<SermonYear>(
      future: _sermonYear,
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return Text(
            'Could not load sermons: ${snapshot.error}',
            style: TextStyle(color: Theme.of(context).colorScheme.error),
          );
        }
        final sermonYear = snapshot.data;
        if (sermonYear == null || sermonYear.sermons.isEmpty) {
          return const Text('Sermons are unavailable.');
        }

        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              sermonYear.title[_language]!,
              style: Theme.of(context).textTheme.titleLarge,
            ),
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
            for (final sermon in sermonYear.sermons)
              ExpansionTile(
                tilePadding: EdgeInsets.zero,
                title: Text(sermon.title[_language]!),
                subtitle: Text(
                  '${sermon.date.toIso8601String().substring(0, 10)} · '
                  '${labels['sabbath']}',
                ),
                childrenPadding: const EdgeInsets.only(bottom: 12),
                children: [
                  Align(
                    alignment: Alignment.centerLeft,
                    child: Text(
                      '${labels['readings']}: ${sermon.readings[_language]}',
                      style: const TextStyle(fontWeight: FontWeight.bold),
                    ),
                  ),
                  const SizedBox(height: 8),
                  Align(
                    alignment: Alignment.centerLeft,
                    child: Text(sermon.explanation[_language]!),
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
  'en': {'language': 'Language', 'readings': 'Bible readings', 'sabbath': 'Sabbath'},
  'sw': {'language': 'Lugha', 'readings': 'Usomaji wa Biblia', 'sabbath': 'Sabato'},
};

class SermonYear {
  const SermonYear({
    required this.year,
    required this.title,
    required this.sermons,
  });

  final int year;
  final Map<String, String> title;
  final List<SabbathSermon> sermons;

  factory SermonYear.fromJson(Map<String, dynamic> json) {
    return SermonYear(
      year: _jsonInt(json['year'], 'year'),
      title: _localized(json['title'], 'title'),
      sermons: _jsonList(json['sermons'], 'sermons')
          .map(
            (item) => SabbathSermon.fromJson(_jsonObject(item, 'sermon')),
          )
          .toList(growable: false),
    );
  }
}

class SabbathSermon {
  const SabbathSermon({
    required this.date,
    required this.title,
    required this.readings,
    required this.explanation,
  });

  final DateTime date;
  final Map<String, String> title;
  final Map<String, String> readings;
  final Map<String, String> explanation;

  factory SabbathSermon.fromJson(Map<String, dynamic> json) {
    final rawDate = _jsonString(json['date'], 'sermon.date');
    final parsedDate = DateTime.tryParse(rawDate);
    if (parsedDate == null) {
      throw const FormatException('Invalid sermon date.');
    }
    return SabbathSermon(
      date: parsedDate,
      title: _localized(json['title'], 'sermon.title'),
      readings: _localized(json['readings'], 'sermon.readings'),
      explanation: _localized(json['explanation'], 'sermon.explanation'),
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
