<<<<<<< HEAD
"""Interface TicketAssist ; communiquer avec l’API uniquement."""
=======
"""Interface TicketAssist. Toutes les opérations métier passent par l’API."""
>>>>>>> 8192092 (added new file)
import os
from pathlib import Path

import pandas as pd
import streamlit as st

from ticket_agent.config import valeurs_env
from ui.client import ApiError, Client
<<<<<<< HEAD

st.set_page_config(page_title="TicketAssist", layout="wide")
st.title("TicketAssist")
st.caption("Qualification, validation humaine et suivi des tickets IT")
local = valeurs_env(Path.cwd() / ".env")
with st.sidebar:
    st.header("Connexion")
    url = st.text_input("Adresse de l’API", os.getenv("TICKET_API_URL", "http://127.0.0.1:8000"))
    key = st.text_input("Clé API", value=os.getenv("TICKET_UI_KEY", local.get("TICKET_API_KEY_CLIENT", "")), type="password")
    st.caption("Clé client : création et consultation. Clé admin : validation et changements de statut.")
try:
    client = Client(url, key)
except ValueError as exc:
    st.error(str(exc))
    st.stop()
try:
    client.health()
    st.success("API prête : modèle chargé")
except ApiError as exc:
    st.warning(str(exc))
    st.info("La consultation reste possible si le modèle est indisponible mais que la base fonctionne.")

creation, suivi, documentation = st.tabs(["Créer un ticket", "Suivi et validation", "Documentation"])

with creation:
    with st.form("creation", clear_on_submit=False):
        titre = st.text_input("Titre", max_chars=160)
        description = st.text_area("Description", height=140, max_chars=2000)
        col1, col2 = st.columns(2)
        impact = col1.selectbox("Impact", ["individuel", "equipe", "organisation"])
        urgence = col2.selectbox("Urgence", ["faible", "normale", "critique"], index=1)
        analyser = st.form_submit_button("Analyser")
        creer = st.form_submit_button("Créer pour validation humaine")
    if analyser or creer:
        payload = {"titre": titre, "description": description, "impact": impact, "urgence": urgence}
        if len(titre.strip()) < 3 or len(description.strip()) < 10:
            st.error("Saisir un titre d’au moins 3 caractères et une description d’au moins 10 caractères.")
        else:
            try:
                if creer:
                    ticket = client.create(payload)
                    st.session_state["derniere_analyse"] = ticket["analyse"]
                    st.success(f"Ticket créé : {ticket['id']} — A_VALIDER")
                else:
                    st.session_state["derniere_analyse"] = client.analyze(payload)
            except ApiError as exc:
                st.error(str(exc))
    if "derniere_analyse" in st.session_state:
        r = st.session_state["derniere_analyse"]
        st.subheader("Dernière proposition calculée")
        c1, c2, c3 = st.columns(3)
        c1.metric("Catégorie", r["categorie"] or "À qualifier")
        c2.metric("Confiance", f"{r['confiance']:.1%}")
        c3.metric("Priorité", r["priorite"])
        st.write("Équipe proposée :", r["equipe"])
        st.info(r["reponse_initiale"])
        if r["escalade"]:
            st.warning("Escalade : " + ", ".join(r["motifs_escalade"]))
        st.caption("Toute création reste A_VALIDER jusqu’à confirmation d’un opérateur administrateur.")

with suivi:
    statut = st.selectbox("Filtre de statut", ["Tous", "A_VALIDER", "NOUVEAU", "EN_COURS", "RESOLU"])
    page = st.number_input("Page", min_value=1, step=1, value=1)
    st.button("Actualiser la liste")
    try:
        liste = client.tickets(None if statut == "Tous" else statut, (int(page) - 1) * 20)
        st.caption(f"{liste['total']} ticket(s) ; 20 par page")
        if liste["items"]:
            tableau = pd.DataFrame([{"id": t["id"], "titre": t["titre"], "statut": t["statut"],
                                     "priorite": t["analyse"]["priorite"], "equipe": t["equipe_validee"] or t["analyse"]["equipe"]}
                                    for t in liste["items"]])
            st.dataframe(tableau, use_container_width=True)
            st.bar_chart(tableau["statut"].value_counts().rename("tickets"))
            st.caption("Graphique limité aux tickets de la page courante.")
        else:
            st.info("Aucun ticket sur cette page.")
    except ApiError as exc:
        st.error(str(exc))
    identifiant = st.text_input("Identifiant du ticket à ouvrir")
    if st.button("Ouvrir le ticket"):
        try:
            st.session_state["ticket_ouvert"] = client.get(identifiant.strip())
        except ApiError as exc:
            st.session_state.pop("ticket_ouvert", None)
            st.error(str(exc))
    if "ticket_ouvert" in st.session_state:
        t = st.session_state["ticket_ouvert"]
        st.subheader(t["titre"])
        st.write(t["description"])
        st.write("Statut :", t["statut"], " — Version :", t["version"])
        st.write("Priorité :", t["analyse"]["priorite"], " — Équipe :", t["equipe_validee"] or t["analyse"]["equipe"])
        st.dataframe(pd.DataFrame(t["historique"]), use_container_width=True)
        if t["resolution"]:
            st.info(t["resolution"])
        actions = {"A_VALIDER": "valider", "NOUVEAU": "demarrer", "EN_COURS": "resoudre", "RESOLU": "reouvrir"}
        with st.form("transition"):
            categorie = st.selectbox("Catégorie confirmée pour la validation", ["acces", "logiciel", "materiel", "reseau"])
            resolution = st.text_area("Compte rendu de résolution", max_chars=2000)
            appliquer = st.form_submit_button("Appliquer : " + actions[t["statut"]])
        if appliquer:
            body = {"action": actions[t["statut"]], "version": t["version"]}
            if t["statut"] == "A_VALIDER":
                body["categorie"] = categorie
            if t["statut"] == "EN_COURS":
                body["resolution"] = resolution
            try:
                st.session_state["ticket_ouvert"] = client.update(t["id"], body)
                st.rerun()
            except ApiError as exc:
                st.error(str(exc))

with documentation:
    st.markdown("""
### Fonctionnement
La classification propose une catégorie. La priorité vient de la matrice impact × urgence.
L’opérateur valide la catégorie et suit les transitions : A_VALIDER → NOUVEAU → EN_COURS → RESOLU.
La réouverture ramène un ticket résolu à EN_COURS. Aucune action technique sur un poste n’est exécutée.

### Données et limites
Le modèle livré se reconstruit sur des tickets **simulés**. Un corpus réel autorisé est nécessaire
pour conclure sur des performances métier. Un score élevé ne garantit pas une catégorie correcte.
Une clé client n’autorise pas les actions d’administration. Ce démonstrateur ne gère pas des comptes individuels.
    """)
=======
from ui.theme import STYLES

STATUTS = {
    "Tous": "Tous les statuts",
    "A_VALIDER": "À valider",
    "NOUVEAU": "Nouveau",
    "EN_COURS": "En cours",
    "RESOLU": "Résolu",
}
CATEGORIES = {"acces": "Accès", "logiciel": "Logiciel", "materiel": "Matériel", "reseau": "Réseau"}
PRIORITES = {"P1": "Critique", "P2": "Élevée", "P3": "Modérée", "P4": "Faible"}
COULEURS_PRIORITES = {"P1": "red", "P2": "orange", "P3": "blue", "P4": "green"}
ESCALADES = {
    "criticite_P1": "priorité critique",
    "hors_vocabulaire": "description hors du vocabulaire du modèle",
    "confiance_insuffisante": "confiance insuffisante",
}
ACTIONS = {"A_VALIDER": "valider", "NOUVEAU": "demarrer", "EN_COURS": "resoudre", "RESOLU": "reouvrir"}
LIBELLES_ACTIONS = {
    "creation": "Création",
    "valider": "Validation",
    "demarrer": "Prise en charge",
    "resoudre": "Résolution",
    "reouvrir": "Réouverture",
}

st.set_page_config(page_title="TicketAssist", page_icon=":material/confirmation_number:", layout="wide")
st.html(STYLES)
st.html("""
<section class="ticket-hero" aria-labelledby="ticket-title">
  <h1 id="ticket-title">Gestion des tickets IT</h1>
  <p>Qualifiez les demandes, validez leur affectation et suivez leur résolution.</p>
</section>
""")

local = valeurs_env(Path.cwd() / ".env")
with st.sidebar:
    st.subheader(":material/confirmation_number: TicketAssist")
    st.divider()
    st.markdown("**:material/settings: Connexion**")
    url = st.text_input("Adresse de l’API", os.getenv("TICKET_API_URL", "http://127.0.0.1:8000"))
    key = st.text_input("Clé API", value=os.getenv("TICKET_UI_KEY", local.get("TICKET_API_KEY_CLIENT", "")),
                        type="password")
    st.caption("La clé client permet de créer et consulter. La clé admin permet aussi de valider et traiter.")

try:
    client = Client(url, key)
except ValueError as exc:
    st.error(str(exc), icon=":material/error:")
    st.stop()

with st.sidebar:
    try:
        client.health()
        st.success("API prête : modèle chargé", icon=":material/check_circle:")
    except ApiError as exc:
        st.warning(str(exc), icon=":material/warning:")
        st.caption("Le suivi reste accessible si la base répond.")

creation, suivi, documentation = st.tabs([
    ":material/add_circle: Créer un ticket",
    ":material/view_list: Suivi et validation",
    ":material/help: Guide",
])

with creation:
    saisie, proposition = st.columns([1.5, 1], gap="medium")
    with saisie, st.form("creation", clear_on_submit=False):
        st.subheader(":material/edit_note: Nouvelle demande")
        titre = st.text_input("Titre", max_chars=160, placeholder="Ex. Plusieurs postes ne se connectent plus au Wi-Fi")
        description = st.text_area("Description", height=145, max_chars=2000,
                                   placeholder="Décrivez les symptômes, le contexte et les personnes touchées.")
        col1, col2 = st.columns(2)
        impact = col1.selectbox("Impact", ["individuel", "equipe", "organisation"],
                                format_func={"individuel": "Individuel", "equipe": "Équipe",
                                             "organisation": "Organisation"}.__getitem__)
        urgence = col2.selectbox("Urgence", ["faible", "normale", "critique"], index=1, format_func=str.capitalize)
        analyser = st.form_submit_button("Analyser", icon=":material/search:")
        creer = st.form_submit_button("Créer pour validation humaine", type="primary", icon=":material/add_task:")
    if analyser or creer:
        payload = {"titre": titre, "description": description, "impact": impact, "urgence": urgence}
        with saisie:
            if len(titre.strip()) < 3 or len(description.strip()) < 10:
                st.error("Saisir un titre d’au moins 3 caractères et une description d’au moins 10 caractères.")
            else:
                try:
                    if creer:
                        ticket = client.create(payload)
                        st.session_state["derniere_analyse"] = ticket["analyse"]
                        st.success(f"Ticket créé : {ticket['id']} · À valider", icon=":material/check_circle:")
                    else:
                        st.session_state["derniere_analyse"] = client.analyze(payload)
                except ApiError as exc:
                    st.error(str(exc), icon=":material/error:")
    with proposition, st.container(border=True):
        st.subheader(":material/analytics: Résultat de l’analyse")
        if "derniere_analyse" in st.session_state:
            r = st.session_state["derniere_analyse"]
            c1, c2, c3 = st.columns(3)
            c1.metric("Catégorie", CATEGORIES.get(r["categorie"], "À qualifier"))
            c2.metric("Confiance", f"{r['confiance']:.1%}")
            c3.metric("Priorité", r["priorite"])
            priorite = r["priorite"]
            st.markdown(f":{COULEURS_PRIORITES[priorite]}-background[**{priorite} · {PRIORITES[priorite]}**]")
            st.markdown("**:material/groups: Équipe proposée**")
            st.write(r["equipe"])
            st.markdown("**:material/chat: Première réponse**")
            st.info(r["reponse_initiale"])
            if r["escalade"]:
                motifs = [ESCALADES.get(motif, motif) for motif in r["motifs_escalade"]]
                st.warning("Escalade : " + ", ".join(motifs), icon=":material/priority_high:")
            st.caption("Un administrateur confirme le classement avant la prise en charge.")
        else:
            st.write("Analysez la demande pour afficher la catégorie, la priorité et l’équipe proposées.")
            st.divider()
            st.markdown("**:material/flag: Niveaux de priorité**")
            st.html("""
<dl class="priorites">
  <dt class="p1">P1</dt><dd>Critique</dd>
  <dt class="p2">P2</dt><dd>Élevée</dd>
  <dt class="p3">P3</dt><dd>Modérée</dd>
  <dt class="p4">P4</dt><dd>Faible</dd>
</dl>
""")

with suivi:
    with st.container(border=True):
        st.subheader(":material/inbox: File des tickets")
        filtres, pagination, actualisation = st.columns([3, 1, 1.5], vertical_alignment="bottom")
        statut = filtres.selectbox("Filtre de statut", list(STATUTS), format_func=STATUTS.__getitem__)
        page = pagination.number_input("Page", min_value=1, step=1, value=1)
        actualisation.button("Actualiser la liste", icon=":material/refresh:", use_container_width=True)
        try:
            liste = client.tickets(None if statut == "Tous" else statut, (int(page) - 1) * 20)
            st.caption(f"{liste['total']} ticket(s) · 20 par page")
            if liste["items"]:
                tableau = pd.DataFrame([
                    {"id": t["id"], "titre": t["titre"], "statut": STATUTS[t["statut"]],
                     "priorite": t["analyse"]["priorite"], "equipe": t["equipe_validee"] or t["analyse"]["equipe"]}
                    for t in liste["items"]
                ])
                st.dataframe(tableau, use_container_width=True, hide_index=True, column_config={
                    "id": "Identifiant", "titre": "Titre", "statut": "Statut", "priorite": "Priorité", "equipe": "Équipe",
                })
                with st.expander("Répartition des statuts sur cette page", icon=":material/bar_chart:"):
                    st.bar_chart(tableau["statut"].value_counts().rename("Tickets"),
                                 x_label="Tickets", y_label="Statut", color="#126b77", horizontal=True, height=185)
            else:
                st.info("Aucun ticket sur cette page.", icon=":material/inbox:")
        except ApiError as exc:
            st.error(str(exc), icon=":material/error:")

    with st.container(border=True):
        st.subheader(":material/folder_open: Détail d’un ticket")
        entree, ouverture = st.columns([4, 1.5], vertical_alignment="bottom")
        identifiant = entree.text_input("Identifiant du ticket à ouvrir", placeholder="Copiez l’identifiant dans la liste.")
        if ouverture.button("Ouvrir le ticket", icon=":material/folder_open:", use_container_width=True):
            try:
                st.session_state["ticket_ouvert"] = client.get(identifiant.strip())
            except ApiError as exc:
                st.session_state.pop("ticket_ouvert", None)
                st.error(str(exc), icon=":material/error:")
        if "ticket_ouvert" in st.session_state:
            t = st.session_state["ticket_ouvert"]
            st.divider()
            st.text(t["titre"])
            st.write(t["description"])
            st.caption(f"{STATUTS[t['statut']]} · Version {t['version']} · {t['id']}")
            priorite = t["analyse"]["priorite"]
            st.markdown(f":{COULEURS_PRIORITES[priorite]}-background[**{priorite} · {PRIORITES[priorite]}**]")
            st.write("Équipe :", t["equipe_validee"] or t["analyse"]["equipe"])
            with st.expander("Historique des actions", icon=":material/history:"):
                historique = pd.DataFrame([
                    {**event, "action": LIBELLES_ACTIONS.get(event["action"], event["action"])}
                    for event in t["historique"]
                ])
                st.dataframe(historique, use_container_width=True, hide_index=True, column_config={
                    "at": "Date et heure", "action": "Action", "role": "Rôle", "details": "Détails",
                })
            if t["resolution"]:
                st.markdown("**Compte rendu de résolution**")
                st.info(t["resolution"])
            action = ACTIONS[t["statut"]]
            body = {"action": action, "version": t["version"]}
            with st.form("transition"):
                if action == "valider":
                    body["categorie"] = st.selectbox("Catégorie confirmée pour la validation", list(CATEGORIES),
                                                     format_func=CATEGORIES.__getitem__)
                if action == "resoudre":
                    body["resolution"] = st.text_area("Compte rendu de résolution", max_chars=2000)
                appliquer = st.form_submit_button(f"Appliquer : {action}", type="primary",
                                                   icon=":material/check_circle:")
            if appliquer:
                try:
                    st.session_state["ticket_ouvert"] = client.update(t["id"], body)
                    st.rerun()
                except ApiError as exc:
                    st.error(str(exc), icon=":material/error:")

with documentation:
    with st.container(border=True):
        st.subheader(":material/route: Cycle de traitement")
        st.markdown("""
1. **À valider** · La demande est enregistrée. Un administrateur confirme la catégorie.
2. **Nouveau** · Le ticket est affecté à l’équipe correspondante.
3. **En cours** · L’équipe prend en charge la demande et renseigne le compte rendu.
4. **Résolu** · Le compte rendu est conservé dans l’historique. Une réouverture ramène le ticket en cours.
""")
    with st.container(border=True):
        st.subheader(":material/info: Comment lire une analyse")
        st.write("La priorité combine l’impact et l’urgence. Le score de confiance concerne la catégorie proposée.")
        st.write("Le modèle est entraîné sur des tickets simulés. Les propositions sont vérifiées par un administrateur.")

>>>>>>> 8192092 (added new file)
