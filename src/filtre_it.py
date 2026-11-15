import re

POS = re.compile(
    r"d[eé]veloppeu|\bdeveloper\b|\bdata\b|\bdevops\b|cybers[eé]curit|informatique|\bsysadmin\b|"
    r"\bsoftware\b|full ?stack|back-?end|front-?end|\bpython\b|\bjava\b|\bsql\b|\bcloud\b|\bsi\b|"
    r"\bit\b|\bia\b|machine learning|help ?desk|programmeur|testeur|"
    r"administrateur (?:syst|r[eé]seau|base)|ing[eé]nieur (?:logiciel|syst|cloud|r[eé]seau)|"
    r"technicien (?:support|informatique)|product owner|scrum")
NEG = re.compile(
    r"r[eé]seaux? (?:de chaleur|de distribution|divers|de canalisation|de voyageurs|ferr)|voiries|"
    r"[eé]lectricien|canalisation|business developer|"
    r"d[eé]veloppeu\w* (?:commercial|immobilier|business)|d[eé]veloppement (?:commercial|immobilier)")


def est_informatique_data(titre, codes_rome=None):
    t = str(titre or "").lower().replace("&amp;", "&")
    codes = [str(c) for c in (codes_rome if codes_rome is not None else [])]
    if any(c.startswith("M18") for c in codes):
        return True
    return bool(POS.search(t)) and not NEG.search(t)
