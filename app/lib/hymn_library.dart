import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:url_launcher/url_launcher.dart';

class HymnLibrary extends StatefulWidget {
  const HymnLibrary({super.key, this.onOpenFailure});

  final ValueChanged<Uri>? onOpenFailure;

  @override
  State<HymnLibrary> createState() => _HymnLibraryState();
}

class _HymnLibraryState extends State<HymnLibrary> {
  late Future<HymnCatalog> _catalog;

  @override
  void initState() {
    super.initState();
    _catalog = _loadCatalog();
  }

  Future<HymnCatalog> _loadCatalog() async {
    final json = await rootBundle.loadString('assets/hymns/catalog.json');
    final decoded = jsonDecode(json);
    if (decoded is! Map<String, dynamic>) {
      throw const FormatException('Hymn catalog must be a JSON object.');
    }
    return HymnCatalog.fromJson(decoded);
  }

  Future<void> _openSource(HymnSource source) async {
    final launched = await launchUrl(
      source.url,
      mode: LaunchMode.externalApplication,
    );
    if (!launched) widget.onOpenFailure?.call(source.url);
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<HymnCatalog>(
      future: _catalog,
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return Text(
            'Could not load hymn catalog: ${snapshot.error}',
            style: TextStyle(color: Theme.of(context).colorScheme.error),
          );
        }
        final catalog = snapshot.data;
        if (catalog == null) {
          return const Text('Hymn catalog is unavailable.');
        }

        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(catalog.notice),
            const SizedBox(height: 12),
            for (final collection in catalog.collections)
              Card(
                child: ListTile(
                  leading: const Icon(Icons.music_note),
                  title: Text(collection.name),
                  subtitle: Text(
                    '${collection.language.toUpperCase()} · '
                    '${collection.availability}',
                  ),
                ),
              ),
            const SizedBox(height: 8),
            for (final source in catalog.sources)
              Padding(
                padding: const EdgeInsets.only(bottom: 8),
                child: OutlinedButton.icon(
                  onPressed: () => _openSource(source),
                  icon: const Icon(Icons.open_in_new),
                  label: Text('Browse ${source.name}'),
                ),
              ),
          ],
        );
      },
    );
  }
}

class HymnCatalog {
  const HymnCatalog({
    required this.notice,
    required this.collections,
    required this.sources,
  });

  final String notice;
  final List<HymnCollection> collections;
  final List<HymnSource> sources;

  factory HymnCatalog.fromJson(Map<String, dynamic> json) {
    return HymnCatalog(
      notice: _jsonString(json['notice'], 'notice'),
      collections: _jsonList(json['collections'], 'collections')
          .map(
            (item) => HymnCollection.fromJson(_jsonObject(item, 'collection')),
          )
          .toList(growable: false),
      sources: _jsonList(json['sources'], 'sources')
          .map((item) => HymnSource.fromJson(_jsonObject(item, 'source')))
          .toList(growable: false),
    );
  }
}

class HymnCollection {
  const HymnCollection({
    required this.name,
    required this.language,
    required this.availability,
  });

  final String name;
  final String language;
  final String availability;

  factory HymnCollection.fromJson(Map<String, dynamic> json) {
    return HymnCollection(
      name: _jsonString(json['name'], 'collection.name'),
      language: _jsonString(json['language'], 'collection.language'),
      availability: _jsonString(
        json['availability'],
        'collection.availability',
      ),
    );
  }
}

class HymnSource {
  const HymnSource({required this.name, required this.url});

  final String name;
  final Uri url;

  factory HymnSource.fromJson(Map<String, dynamic> json) {
    final url = Uri.tryParse(_jsonString(json['url'], 'source.url'));
    if (url == null || url.scheme != 'https' || url.host.isEmpty) {
      throw const FormatException('source.url must be a valid HTTPS URL.');
    }
    return HymnSource(
      name: _jsonString(json['name'], 'source.name'),
      url: url,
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
