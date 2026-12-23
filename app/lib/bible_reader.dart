import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

class BibleReader extends StatefulWidget {
  const BibleReader({super.key});

  @override
  State<BibleReader> createState() => _BibleReaderState();
}

class _BibleReaderState extends State<BibleReader> {
  String _language = 'en';
  String _bookId = 'GEN';
  int _chapterNumber = 1;
  late Future<BibleTranslation> _translation;

  @override
  void initState() {
    super.initState();
    _translation = _loadBible(_language);
  }

  Future<BibleTranslation> _loadBible(String language) async {
    final json = await rootBundle.loadString('assets/bibles/$language.json');
    final decoded = jsonDecode(json);
    if (decoded is! Map<String, dynamic>) {
      throw const FormatException('Bible data must be a JSON object.');
    }
    return BibleTranslation.fromJson(decoded);
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        DropdownButtonFormField<String>(
          value: _language,
          decoration: const InputDecoration(labelText: 'Language'),
          items: const [
            DropdownMenuItem(value: 'en', child: Text('English')),
            DropdownMenuItem(value: 'sw', child: Text('Kiswahili')),
          ],
          onChanged: (language) {
            if (language == null) return;
            setState(() {
              _language = language;
              _bookId = 'GEN';
              _chapterNumber = 1;
              _translation = _loadBible(language);
            });
          },
        ),
        const SizedBox(height: 8),
        Text(
          _language == 'sw'
              ? 'Maandishi ya Nandi (niq, NIQNFB) yanasubiri ruhusa kutoka Kenya '
                  'Bible Resources / Bible Society of Kenya.'
              : 'Nandi (niq, NIQNFB) text is pending permission from Kenya Bible '
                  'Resources / Bible Society of Kenya.',
        ),
        const SizedBox(height: 16),
        FutureBuilder<BibleTranslation>(
          future: _translation,
          builder: (context, snapshot) {
            if (snapshot.connectionState != ConnectionState.done) {
              return const Center(child: CircularProgressIndicator());
            }
            if (snapshot.hasError) {
              return Text(
                'Could not load Bible text: ${snapshot.error}',
                style: TextStyle(color: Theme.of(context).colorScheme.error),
              );
            }
            final translation = snapshot.data;
            if (translation == null) {
              return const Text('Bible text is unavailable.');
            }
            final book = translation.books.firstWhere(
              (candidate) => candidate.id == _bookId,
              orElse: () => translation.books.first,
            );
            final chapter = book.chapters.firstWhere(
              (candidate) => candidate.number == _chapterNumber,
              orElse: () => book.chapters.first,
            );

            return Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text(
                  translation.name,
                  style: Theme.of(context).textTheme.titleMedium,
                ),
                Text(
                  translation.license,
                  style: Theme.of(context).textTheme.bodySmall,
                ),
                const SizedBox(height: 8),
                DropdownButtonFormField<String>(
                  value: book.id,
                  decoration: const InputDecoration(labelText: 'Book'),
                  items: translation.books
                      .map(
                        (item) => DropdownMenuItem(
                          value: item.id,
                          child: Text(item.name),
                        ),
                      )
                      .toList(),
                  onChanged: (bookId) {
                    if (bookId == null) return;
                    setState(() {
                      _bookId = bookId;
                      _chapterNumber = 1;
                    });
                  },
                ),
                const SizedBox(height: 8),
                DropdownButtonFormField<int>(
                  value: chapter.number,
                  decoration: const InputDecoration(labelText: 'Chapter'),
                  items: book.chapters
                      .map(
                        (item) => DropdownMenuItem(
                          value: item.number,
                          child: Text('${item.number}'),
                        ),
                      )
                      .toList(),
                  onChanged: (number) {
                    if (number == null) return;
                    setState(() => _chapterNumber = number);
                  },
                ),
                const SizedBox(height: 12),
                for (final verse in chapter.verses)
                  Padding(
                    padding: const EdgeInsets.symmetric(vertical: 4),
                    child: SelectableText.rich(
                      TextSpan(
                        children: [
                          TextSpan(
                            text: '${verse.number} ',
                            style: const TextStyle(fontWeight: FontWeight.bold),
                          ),
                          TextSpan(text: verse.text),
                        ],
                      ),
                    ),
                  ),
                const SizedBox(height: 16),
              ],
            );
          },
        ),
      ],
    );
  }
}

class BibleTranslation {
  const BibleTranslation({
    required this.name,
    required this.license,
    required this.books,
  });

  final String name;
  final String license;
  final List<BibleBook> books;

  factory BibleTranslation.fromJson(Map<String, dynamic> json) {
    final metadata = _jsonObject(json['translation'], 'translation');
    return BibleTranslation(
      name: _jsonString(metadata['name'], 'translation.name'),
      license: _jsonString(metadata['license'], 'translation.license'),
      books: _jsonList(json['books'], 'books')
          .map((item) => BibleBook.fromJson(_jsonObject(item, 'book')))
          .toList(growable: false),
    );
  }
}

class BibleBook {
  const BibleBook({
    required this.id,
    required this.name,
    required this.chapters,
  });

  final String id;
  final String name;
  final List<BibleChapter> chapters;

  factory BibleBook.fromJson(Map<String, dynamic> json) {
    return BibleBook(
      id: _jsonString(json['id'], 'book.id'),
      name: _jsonString(json['name'], 'book.name'),
      chapters: _jsonList(json['chapters'], 'book.chapters')
          .map((item) => BibleChapter.fromJson(_jsonObject(item, 'chapter')))
          .toList(growable: false),
    );
  }
}

class BibleChapter {
  const BibleChapter({required this.number, required this.verses});

  final int number;
  final List<BibleVerse> verses;

  factory BibleChapter.fromJson(Map<String, dynamic> json) {
    return BibleChapter(
      number: _jsonInt(json['number'], 'chapter.number'),
      verses: _jsonList(json['verses'], 'chapter.verses')
          .map((item) => BibleVerse.fromJson(_jsonObject(item, 'verse')))
          .toList(growable: false),
    );
  }
}

class BibleVerse {
  const BibleVerse({required this.number, required this.text});

  final int number;
  final String text;

  factory BibleVerse.fromJson(Map<String, dynamic> json) {
    return BibleVerse(
      number: _jsonInt(json['number'], 'verse.number'),
      text: _jsonString(json['text'], 'verse.text'),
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

String _jsonString(Object? value, String field) {
  if (value is String && value.isNotEmpty) return value;
  throw FormatException('$field must be a non-empty string.');
}

int _jsonInt(Object? value, String field) {
  if (value is int && value > 0) return value;
  throw FormatException('$field must be a positive integer.');
}
