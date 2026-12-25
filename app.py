import streamlit as st
import pandas as pd
from p3_chvatal.chvatal import chvatal
from p4_branch_bound.branch_bound import branch_and_bound

st.set_page_config(page_title='GL_C2 - P3 & P4', page_icon='🧪', layout='wide')

st.title('GL_C2 — P3 Chvátal & P4 Branch and Bound')
st.caption('P4 réutilise directement la fonction borne_superieure_initiale de P3.')

tab1, tab2 = st.tabs(["Application", "Équipe"])

# ==========================================
# PAGE 1 : APPLICATION P3 ET P4
# ==========================================

with tab1:

    # Instance de reference reprise du test P3.
    example = {
        'U': ['E1', 'E2', 'E3', 'E4', 'E5', 'E6'],
        'tests': [
            {'id': 't1', 'duree': 2, 'couvre': {'E1', 'E6'}},
            {'id': 't2', 'duree': 1, 'couvre': {'E2'}},
            {'id': 't3', 'duree': 4, 'couvre': {'E2', 'E3'}},
            {'id': 't4', 'duree': 3, 'couvre': {'E3', 'E4'}},
            {'id': 't5', 'duree': 12, 'couvre': {'E1', 'E2', 'E3', 'E4'}},
            {'id': 't6', 'duree': 2, 'couvre': {'E1', 'E6'}},
            {'id': 't7', 'duree': 3, 'couvre': {'E4', 'E5'}},
        ]
    }

    with st.sidebar:
        st.header('Données du problème')
        mode = st.radio('Instance', ['Exemple de P3', 'Saisie personnalisée'])

        if mode == 'Saisie personnalisée':
            req_text = st.text_input(
                'Exigences (séparées par des virgules)',
                'E1, E2, E3'
            )
            U = [x.strip() for x in req_text.split(',') if x.strip()]

            rows = st.text_area(
                'Tests : une ligne par test, format id;durée;exigences séparées par virgules',
                't1;2;E1,E2\nt2;3;E2,E3\nt3;1;E1,E3'
            )

            tests = []
            try:
                for line in rows.splitlines():
                    if not line.strip():
                        continue
                    tid, duration, covered = line.split(';')
                    tests.append({
                        'id': tid.strip(),
                        'duree': float(duration),
                        'couvre': {
                            x.strip()
                            for x in covered.split(',')
                            if x.strip()
                        }
                    })
                instance = {'U': U, 'tests': tests}

            except Exception:
                st.error('Format invalide. Respectez : id;durée;E1,E2')
                instance = {'U': [], 'tests': []}

        else:
            instance = example

        run = st.button(
            'Exécuter P3 puis P4',
            type='primary',
            use_container_width=True
        )

    st.subheader('Instance utilisée')
    st.write('Exigences :', ', '.join(instance['U']))

    st.dataframe(
        pd.DataFrame([
            {
                'Test': t['id'],
                'Durée': t['duree'],
                'Exigences couvertes': ', '.join(sorted(t['couvre']))
            }
            for t in instance['tests']
        ]),
        use_container_width=True,
        hide_index=True
    )

    if run:
        try:
            x3, cost3 = chvatal(instance)
            result = branch_and_bound(instance, utiliser_chvatal=True)

            c1, c2, c3 = st.columns(3)
            c1.metric('Coût Chvátal (P3)', cost3)
            c2.metric('UB initiale de P4', result['UB_initiale'])
            c3.metric('Coût optimal (P4)', result['cout'])

            st.success(
                'Solution P3 : ' +
                ', '.join(instance['tests'][i]['id'] for i in x3)
            )

            st.success(
                'Solution P4 : ' +
                ', '.join(
                    instance['tests'][i]['id']
                    for i in result['solution']
                )
            )

            st.subheader('Statistiques Branch & Bound')

            a, b, c, d = st.columns(4)
            a.metric('Nœuds visités', result['visites'])
            b.metric('Nœuds développés', result['developpes'])
            c.metric('Élagages R1', result['R1'])
            d.metric('Élagages R2', result['R2'])

            st.subheader('Trace de recherche')

            df = pd.DataFrame(result['trace'])
            st.dataframe(df, use_container_width=True, hide_index=True)

            st.download_button(
                'Télécharger la trace CSV',
                df.to_csv(index=False).encode('utf-8'),
                'trace_branch_bound.csv',
                'text/csv'
            )

        except Exception as exc:
            st.error(str(exc))

    else:
        st.info(
            'Choisissez l’instance puis cliquez sur « Exécuter P3 puis P4 ».'
        )


# ==========================================
# PAGE 2 : EQUIPE DU PROJET
# ==========================================

with tab2:

    st.header("Équipe GL 3")
    st.write("Membres du groupe :")

    membres = [
        "Boudjada Afaf",
        "Ismail Chemsedhiaa",
        "Douha Douaa",
        "Chouiref Mohamed Tahar",
        "Kaddar Hibat Allah",
        "Adem Zahia",
        "Mokadem Maria"
    ]

    for i, membre in enumerate(membres, start=1):
        st.write(f"**{i}.** {membre}")

    st.divider()

    st.subheader("Projet")
    st.write("GL_C2 — P3 Chvátal & P4 Branch and Bound")

    st.write("Application développée avec Python et Streamlit.")
