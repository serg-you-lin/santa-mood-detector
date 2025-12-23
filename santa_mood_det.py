# -*- coding: utf-8 -*-

import streamlit as st
import random

st.set_page_config(page_title="🎄 Santa Mood Detector", page_icon="🎅")

st.title("🎅 Santa Mood Detector")
st.write("Scrivi cosa hai fatto recentemente e scopri se sei sulla lista **Lista dei Buoni** o **Lista dei Cattivi** 🎄")

# text = st.text_area(
#     "📝 Racconta il tuo ultimo periodo:",
#     placeholder="Ho lavorato tanto ma ho aiutato un collega e imparato cose nuove"
# )
text = st.text_area(
    "📝 Racconta il tuo ultimo periodo:",
    placeholder="Ho lavorato tanto ma ho aiutato un collega e imparato cose nuove",
    height=180
)


GOOD = {
    "aiutato": 10,
    "condiviso": 10,
    "imparato": 10,
    "collaborato": 10,
    "automatizzato": 15,
    "supporto": 15,
    "supportato": 15,
    "sopportato": 20,
    "risolto": 15,
    "organizzato": 15,
    "donato": 20,
    "migliorato": 20,
    "costruito": 15,
    "pagato": 30,
    "finito": 30,
    "rispettato": 25,
    "RAL": 25,
    "salvato": 25,
    "straordinari": 15,
    "pace": 20,
    "parametrico": 25,
}

BAD = {
    "urlato": -10,
    "litigato": -15,
    "rimandato": -10,
    "rotto": -15,
    "perso": -10,
    "bug": -5,
    "tardi": -5,
    "stress": -10,
    "sbagliato": -15,
    "odio": -20,
    "parolacce": -20,
    "incazzato": -15,
    "bestemmiato": -20,
    "manuale": -215,
    "tradito": -30,
    "capo": -10,
    "mutua": -15,
    "stakanovista": -30,
    "arrabbiato": -10,
    "incazzato": -20,
}

def big_message(text, color="#d32f2f"):
    st.markdown(
        f"""
        <div style="
            font-size: 36px;
            font-weight: bold;
            text-align: center;
            color: {color};
            margin-top: 30px;
        ">
            {text}
        </div>
        """,
        unsafe_allow_html=True
    )


def calcola_punteggio(text, GOOD, BAD):
    """
    Calcola il punteggio "Nice/Naughty" del testo.

    text : str
        Testo inserito dall'utente
    GOOD : dict
        Parole buone con peso positivo
    BAD : dict
        Parole cattive con peso negativo

    Restituisce:
        int : punteggio finale (0-100)
    """
    import random
    import re

    # base score
    score = 50

    # pulizia testo: minuscolo e rimozione punteggiatura
    lower = re.sub(r"[^\w\s]", "", text.lower())

    # aggiunge punteggio per parole GOOD
    for word, value in GOOD.items():
        count = lower.count(word)
        score += value * count

    # aggiunge punteggio per parole BAD
    for word, value in BAD.items():
        count = lower.count(word)
        score += value * count

    # fine-tuning casuale
    score += random.randint(-5, 5)

    # clamp tra 0 e 100
    score = max(0, min(100, score))

    return score


if st.button("🎁 Chiedi a Babbo Natale"):
    if not text.strip():
        st.warning("Scrivi qualcosa, Babbo Natale ascolta tutti 😉")
    else:
        score = calcola_punteggio(text, GOOD, BAD)


        st.markdown("---")

        if score >= 80:
            big_message(f"⭐ GOD LIST 👑<br>{score}%", color="#1b5e20")
            st.markdown(
                "<p style='text-align:center; font-size:20px;'>"
                "Sei un essere leggendario 🎅✨<br>"
                "Non è necessario che tu abbia regali!!! 🎁"
                "</p>",
                unsafe_allow_html=True
            )
        
        elif score >= 60 and score < 80:
            big_message(f"🎄 NICE LIST 🎄<br>{score}%", color="#2e7d32")
            st.markdown(
                "<p style='text-align:center; font-size:20px;'>"
                "Babbo Natale è orgoglioso di te 🎅✨<br>"
                "Gli elfi stanno già impacchettando i regali 🎁"
                "</p>",
                unsafe_allow_html=True
            )
        elif score >= 40 and score < 60:
            big_message(f"😈 NAUGHTY LIST 😈<br>{score}%", color="#c62828")
            st.markdown(
                "<p style='text-align:center; font-size:20px;'>"
                "Babbo Natale ti tiene d'occhio 👀<br>"
                "C'è ancora tempo per redimerti 😄"
                "</p>",
                unsafe_allow_html=True
            )

        else:
            big_message(f"💀 EVIL LIST 🔥<br>{score}%", color="#b71c1c")
            st.markdown(
                "<p style='text-align:center; font-size:20px;'>"
                "Hai ucciso il Natale 👀<br>"
                "Il carbone ti verrà recapitato in giornata 😄"
                "</p>",
                unsafe_allow_html=True
            )
            
        # if score >= 60:
        #     st.success(f"🎄 NICE LIST! ({score}%)")
        #     st.write("Babbo Natale è orgoglioso di te 🎅✨")
        # else:
        #     st.error(f"😈 NAUGHTY LIST ({score}%)")
        #     st.write("C'è ancora tempo per redimerti 😄")
