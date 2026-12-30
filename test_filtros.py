"""Testes do filtro "só vagas de Flutter".

Os títulos bloqueados são reais: vieram da busca do LinkedIn por
keywords=flutter e foram enviados ao Telegram em 29-30/12/2026 com
Match Baixo, porque a busca da plataforma não é por título e o bot
não conferia se a vaga era de Flutter.

Rodar: python -m unittest test_filtros -v
"""

import unittest

from main import eh_vaga_flutter, filtros_basicos


class TestEhVagaFlutter(unittest.TestCase):
    def test_flutter_no_titulo_passa(self):
        for titulo in [
            "Flutter Developer – Authentication - Remote work | REF#309096",
            "Master Flutter Developer, Brazil",
            "Tech Lead Flutter, Brazil",
            "Desenvolvedor Mobile Sênior (Flutter)",
            "Especialista Mobile Flutter",
        ]:
            self.assertTrue(eh_vaga_flutter(titulo), titulo)

    def test_ruido_do_linkedin_bloqueia(self):
        for titulo in [
            "Senior Forward Deployed Engineer",
            "Director, Forward Deployed Engineering",
            "Principal Forward Deployed Engineer",
            "Territory Sales Manager - Região Sul",
            "IT Analyst III",
        ]:
            self.assertFalse(eh_vaga_flutter(titulo), titulo)

    def test_mobile_generico_precisa_de_flutter_confirmado(self):
        titulo = "Desenvolvedor Mobile Sênior"
        # Sem texto extra (Gupy/LinkedIn/Inhire): não dá para confirmar.
        self.assertFalse(eh_vaga_flutter(titulo))
        # Tags do ProgramaThor / descrição da Solides confirmando Flutter.
        self.assertTrue(eh_vaga_flutter(titulo, texto_extra="Flutter Dart BLoC"))
        self.assertTrue(
            eh_vaga_flutter(titulo, texto_extra="Experiência com Flutter e Dart")
        )
        # Mobile de outra stack continua fora.
        self.assertFalse(
            eh_vaga_flutter(titulo, texto_extra="React Native e TypeScript")
        )


class TestFiltrosBasicos(unittest.TestCase):
    def test_bloqueia_sem_flutter(self):
        bloqueada, motivo = filtros_basicos(
            "Territory Sales Manager - Região Sul", "Fluke Corporation"
        )
        self.assertTrue(bloqueada)
        self.assertIn("Sem Flutter", motivo)

    def test_bloqueia_cargo_nao_dev_mesmo_com_flutter(self):
        bloqueada, _ = filtros_basicos("Flutter Sales Manager", "Empresa X")
        self.assertTrue(bloqueada)

    def test_aceita_flutter(self):
        bloqueada, _ = filtros_basicos("Tech Lead Flutter, Brazil", "CI&T")
        self.assertFalse(bloqueada)


if __name__ == "__main__":
    unittest.main()
