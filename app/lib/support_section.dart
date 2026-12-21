import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

Future<bool> launchSupport(String uriString) async {
  final uri = Uri.parse(uriString);
  if (!await canLaunchUrl(uri)) {
    return false;
  }

  return launchUrl(uri);
}

Widget buildSupportSection({ValueChanged<String>? onLaunchFailure}) {
  Future<void> launch(String uri) async {
    final launched = await launchSupport(uri);
    if (!launched) {
      onLaunchFailure?.call(uri);
    }
  }

  return Column(
    crossAxisAlignment: CrossAxisAlignment.stretch,
    children: [
      ElevatedButton(
        onPressed: () => launch(
          'mailto:brianbiwott1433@gmail.com?subject=App%20Support',
        ),
        child: const Text('Email Support'),
      ),
      const SizedBox(height: 8),
      ElevatedButton(
        onPressed: () => launch('tel:0758690110'),
        child: const Text('Call Support — Line 1'),
      ),
      const SizedBox(height: 8),
      OutlinedButton(
        onPressed: () => launch('sms:0758690110'),
        child: const Text('Text (SMS) Support — Line 1'),
      ),
      const SizedBox(height: 8),
      ElevatedButton(
        onPressed: () => launch('tel:0793684491'),
        child: const Text('Call Support — Line 2'),
      ),
      const SizedBox(height: 8),
      OutlinedButton(
        onPressed: () => launch('sms:0793684491'),
        child: const Text('Text (SMS) Support — Line 2'),
      ),
    ],
  );
}
