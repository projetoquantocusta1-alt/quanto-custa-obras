import pytest

import atualizar


@pytest.mark.parametrize("erro, codigo", [
    (RuntimeError("api fora do ar"), 1),                    # não pode aparecer como sucesso
    (atualizar.ListaIncompleta("continua amanhã"), 0),      # avançou: normal
])
def test_sem_resposta_da_fonte_falha_e_nao_monta_site_vazio(monkeypatch, tmp_path, erro, codigo):
    def lista(_):
        raise erro
    montou = []
    monkeypatch.setattr(atualizar, "BRUTOS", tmp_path)
    monkeypatch.setattr(atualizar, "coletar_semanal", lambda: None)
    monkeypatch.setattr(atualizar, "coletar_projetos", lista)
    monkeypatch.setattr(atualizar.montagem, "montar", lambda *a, **k: montou.append(1))
    assert atualizar.main([]) == codigo
    assert not montou
