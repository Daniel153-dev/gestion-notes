from gestion_notes.export import exporter_csv


def test_export(tmp_path):
    fichier = tmp_path / "classement.csv"
    exporter_csv([(1, "Carine", 17.0), (2, "Abena", 13.0)], fichier)
    lignes = fichier.read_text(encoding="utf-8").splitlines()
    assert lignes[0] == "rang;nom;moyenne;mention"
    assert lignes[1] == "1;Carine;17.00;Très bien"
