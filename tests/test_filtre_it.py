from filtre_it import est_informatique_data as it


def test_metiers_informatiques_acceptes():
    assert it("Technicien support informatique H/F")
    assert it("Data Engineer - en Alternance H/F")
    assert it("Développeur Full Stack &amp; IA")


def test_code_rome_informatique_suffit():
    assert it("Titre sans mot cle", ["M1805"])


def test_faux_positifs_exclus():
    assert not it("Business Developer - Alternance H/F")
    assert not it("Electricien Monteur Réseaux - Chambéry (H/F)")
    assert not it("Ouvrier / Ouvrière Voiries et Réseaux Divers")


def test_metiers_hors_sujet():
    assert not it("Boulanger / Boulangère")
    assert not it("Infirmier(e) en CDI H/F")


def test_valeurs_absentes():
    assert not it(None, None)
