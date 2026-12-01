import 'package:flutter/material.dart';

void avisar(
  BuildContext context,
  String mensagem, {
  required bool sucesso,
}) {
  final cores = Theme.of(context).colorScheme;

  ScaffoldMessenger.of(context)
    ..hideCurrentSnackBar()
    ..showSnackBar(
      SnackBar(
        content: Text(mensagem),
        backgroundColor: sucesso ? Colors.green : cores.error,
        behavior: SnackBarBehavior.floating,
      ),
    );
}
