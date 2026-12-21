import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

enum DonationProvider { mpesa, airtelMoney }

class DonationSection extends StatefulWidget {
  const DonationSection({super.key});

  @override
  State<DonationSection> createState() => _DonationSectionState();
}

class _DonationSectionState extends State<DonationSection> {
  final _formKey = GlobalKey<FormState>();
  final _amountController = TextEditingController();
  final _phoneController = TextEditingController();
  DonationProvider _provider = DonationProvider.mpesa;

  @override
  void dispose() {
    _amountController.dispose();
    _phoneController.dispose();
    super.dispose();
  }

  void _requestPaymentPrompt() {
    if (!_formKey.currentState!.validate()) {
      return;
    }

    showDialog<void>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Payment setup required'),
        content: Text(
          '${_provider.label} payment prompts are not configured yet. '
          'A secure payment backend and an approved merchant account for '
          'the recipient (0758690110) are needed before a prompt can be sent.',
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(context).pop(),
            child: const Text('OK'),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Form(
      key: _formKey,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          TextFormField(
            controller: _amountController,
            decoration: const InputDecoration(
              labelText: 'Donation amount (KES)',
              border: OutlineInputBorder(),
            ),
            keyboardType: const TextInputType.numberWithOptions(decimal: true),
            inputFormatters: [
              FilteringTextInputFormatter.allow(RegExp(r'[0-9.]')),
            ],
            validator: (value) {
              final amount = double.tryParse(value?.trim() ?? '');
              if (amount == null || !amount.isFinite || amount <= 0) {
                return 'Enter an amount greater than zero';
              }
              return null;
            },
          ),
          const SizedBox(height: 16),
          TextFormField(
            controller: _phoneController,
            decoration: const InputDecoration(
              labelText: 'Your Kenyan mobile number',
              hintText: '07XXXXXXXX',
              border: OutlineInputBorder(),
            ),
            keyboardType: TextInputType.phone,
            inputFormatters: [
              FilteringTextInputFormatter.allow(RegExp(r'[0-9+ ]')),
            ],
            validator: (value) {
              final digits = (value ?? '').replaceAll(RegExp(r'\D'), '');
              if (!RegExp(r'^(?:254|0)?[17]\d{8}$').hasMatch(digits)) {
                return 'Enter a valid Kenyan mobile number';
              }
              return null;
            },
          ),
          const SizedBox(height: 16),
          DropdownButtonFormField<DonationProvider>(
            value: _provider,
            decoration: const InputDecoration(
              labelText: 'Payment method',
              border: OutlineInputBorder(),
            ),
            items: DonationProvider.values
                .map(
                  (provider) => DropdownMenuItem(
                    value: provider,
                    child: Text(provider.label),
                  ),
                )
                .toList(),
            onChanged: (provider) {
              if (provider != null) {
                setState(() => _provider = provider);
              }
            },
          ),
          const SizedBox(height: 16),
          const Text(
            'Donations are intended for 0758690110. A payment prompt will be '
            'sent to the mobile number you enter once provider and merchant '
            'setup is complete.',
          ),
          const SizedBox(height: 16),
          FilledButton(
            onPressed: _requestPaymentPrompt,
            child: const Text('Request payment prompt'),
          ),
        ],
      ),
    );
  }
}

extension on DonationProvider {
  String get label => switch (this) {
        DonationProvider.mpesa => 'M-Pesa',
        DonationProvider.airtelMoney => 'Airtel Money',
      };
}
