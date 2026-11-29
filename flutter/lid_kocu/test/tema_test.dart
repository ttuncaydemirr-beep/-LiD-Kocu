import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lid_kocu/ui/tema.dart';

void main() {
  for (final b in [Brightness.light, Brightness.dark]) {
    testWidgets('govde metni Cairo, tema rengi, 16 px ($b)', (t) async {
      final tema = temaOlustur(b);
      late TextStyle? stil;
      await t.pumpWidget(MaterialApp(
        theme: tema,
        home: Builder(builder: (c) {
          stil = Theme.of(c).textTheme.bodyMedium;
          return const SizedBox();
        }),
      ));
      expect(stil?.fontFamily, 'Cairo');
      expect(stil?.color, tema.colorScheme.onSurface);
      expect(stil?.fontSize, 16);
    });
  }

  for (final b in [Brightness.light, Brightness.dark]) {
    testWidgets('dugme yazilari Cairo ($b)', (t) async {
      await t.pumpWidget(MaterialApp(
        theme: temaOlustur(b),
        home: Scaffold(
          body: Column(children: [
            FilledButton(onPressed: () {}, child: const Text('dolu')),
            OutlinedButton(onPressed: () {}, child: const Text('cerceveli')),
            TextButton(onPressed: () {}, child: const Text('yazi')),
          ]),
        ),
      ));
      for (final m in ['dolu', 'cerceveli', 'yazi']) {
        final rt = t.widget<RichText>(find.descendant(of: find.text(m), matching: find.byType(RichText)));
        expect(rt.text.style?.fontFamily, 'Cairo', reason: m);
      }
    });
  }
}
