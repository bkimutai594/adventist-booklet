import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'bible_reader.dart';

class PrayerReader extends StatefulWidget {
  const PrayerReader({super.key});

  @override
  State<PrayerReader> createState() => _PrayerReaderState();
}

class _PrayerReaderState extends State<PrayerReader> {
  String _language = 'en';
  late Future<PrayerGuideContent> _content;

  @override
  void initState() {
    super.initState();
    _content = _loadContent();
  }

  Future<PrayerGuideContent> _loadContent() async {
    final prayerJson =
        await rootBundle.loadString('assets/prayers/ten-day.json');
    final decoded = jsonDecode(prayerJson);
    if (decoded is! Map<String, dynamic>) {
      throw const FormatException('Prayer guide must be a JSON object.');
    }

    final englishJson =
        jsonDecode(await rootBundle.loadString('assets/bibles/en.json'));
    final swahiliJson =
        jsonDecode(await rootBundle.loadString('assets/bibles/sw.json'));
    if (englishJson is! Map<String, dynamic> ||
        swahiliJson is! Map<String, dynamic>) {
      throw const FormatException('Bible data must be JSON objects.');
    }
    return PrayerGuideContent(
      guide: PrayerGuide.fromJson(decoded),
      bibles: {
        'en': BibleTranslation.fromJson(englishJson),
        'sw': BibleTranslation.fromJson(swahiliJson),
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    final labels = _readerLabels[_language]!;
    return FutureBuilder<PrayerGuideContent>(
      future: _content,
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return Text(
            'Could not load prayers: ${snapshot.error}',
            style: TextStyle(color: Theme.of(context).colorScheme.error),
          );
        }
        final content = snapshot.data;
        if (content == null) {
          return const Text('Prayer guide is unavailable.');
        }
        final bible = content.bibles[_language]!;
        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              content.guide.title[_language]!,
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
            for (final day in content.guide.days)
              ExpansionTile(
                tilePadding: EdgeInsets.zero,
                title: Text(
                  '${labels['day']} ${day.number}: '
                  '${day.heading[_language]}',
                ),
                childrenPadding: const EdgeInsets.only(bottom: 16),
                children: [
                  Align(
                    alignment: Alignment.centerLeft,
                    child: Text(
                      '${labels['reading']}: ${day.reference(bible)}',
                      style: const TextStyle(fontWeight: FontWeight.bold),
                    ),
                  ),
                  const SizedBox(height: 8),
                  for (final verse in day.verses(bible))
                    Padding(
                      padding: const EdgeInsets.only(bottom: 6),
                      child: Align(
                        alignment: Alignment.centerLeft,
                        child: SelectableText.rich(
                          TextSpan(
                            children: [
                              TextSpan(
                                text: '${verse.number} ',
                                style: const TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              TextSpan(text: verse.text),
                            ],
                          ),
                        ),
                      ),
                    ),
                  const SizedBox(height: 8),
                  Align(
                    alignment: Alignment.centerLeft,
                    child: Text(
                      '${labels['prayer']}: ${day.prayer[_language]}',
                    ),
                  ),
                ],
              ),
          ],
        );
      },
    );
  }
}

class PrayerGuideContent {
  const PrayerGuideContent({required this.guide, required this.bibles});

  final PrayerGuide guide;
  final Map<String, BibleTranslation> bibles;
}

class PrayerGuide {
  const PrayerGuide({required this.title, required this.days});

  final Map<String, String> title;
  final List<PrayerDay> days;

  factory PrayerGuide.fromJson(Map<String, dynamic> json) {
    return PrayerGuide(
      title: _localized(json['title'], 'title'),
      days: _jsonList(json['days'], 'days')
          .map((item) => PrayerDay.fromJson(_jsonObject(item, 'day')))
          .toList(growable: false),
    );
  }
}

class PrayerDay {
  const PrayerDay({
    required this.number,
    required this.heading,
    required this.bookId,
    required this.chapter,
    required this.startVerse,
    required this.endVerse,
    required this.prayer,
  });

  final int number;
  final Map<String, String> heading;
  final String bookId;
  final int chapter;
  final int startVerse;
  final int endVerse;
  final Map<String, String> prayer;

  factory PrayerDay.fromJson(Map<String, dynamic> json) {
    final reading = _jsonObject(json['reading'], 'reading');
    return PrayerDay(
      number: _jsonInt(json['day'], 'day'),
      heading: _localized(json['heading'], 'heading'),
      bookId: _jsonString(reading['book_id'], 'reading.book_id'),
      chapter: _jsonInt(reading['chapter'], 'reading.chapter'),
      startVerse: _jsonInt(reading['start_verse'], 'reading.start_verse'),
      endVerse: _jsonInt(reading['end_verse'], 'reading.end_verse'),
      prayer: _localized(json['prayer'], 'prayer'),
    );
  }

  String reference(BibleTranslation bible) {
    final book = _book(bible);
    return '${book.name} $chapter:$startVerse-$endVerse';
  }

  List<BibleVerse> verses(BibleTranslation bible) {
    final book = _book(bible);
    final selectedChapter = book.chapters.firstWhere(
      (item) => item.number == chapter,
      orElse: () => throw FormatException(
        'Chapter $chapter is missing from ${book.name}.',
      ),
    );
    return selectedChapter.verses
        .where(
          (verse) =>
              verse.number >= startVerse && verse.number <= endVerse,
        )
        .toList(growable: false);
  }

  BibleBook _book(BibleTranslation bible) {
    return bible.books.firstWhere(
      (item) => item.id == bookId,
      orElse: () => throw FormatException('Bible book $bookId is missing.'),
    );
  }
}

const Map<String, Map<String, String>> _readerLabels = {
  'en': {
    'language': 'Language',
    'day': 'Day',
    'reading': 'Full Bible reading',
    'prayer': 'Prayer',
  },
  'sw': {
    'language': 'Lugha',
    'day': 'Siku',
    'reading': 'Usomaji kamili wa Biblia',
    'prayer': 'Maombi',
  },
};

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
