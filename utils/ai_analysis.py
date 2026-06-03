def generate_analysis(result, global_score):

    stress = result["stress"]
    anxiety = result["anxiety"]
    mood = result["mood"]
    sleep = result["sleep"]
    motivation = result["motivation"]
    social = result["social"]

    analysis = {}

    # 🧠 PROFIL GLOBAL (IA avancée)
    if global_score >= 75:
        profile = "équilibré"
        tone = "positif"
    elif global_score >= 50:
        profile = "fragilisé"
        tone = "neutre"
    else:
        profile = "en difficulté"
        tone = "alert"

    # 🧠 ANALYSE NARRATIVE (niveau IA)
    if tone == "positif":
        analysis["summary"] = (
            "Ton état général est globalement stable. "
            "Tu sembles gérer correctement tes émotions et ton rythme de vie, "
            "même si certains domaines peuvent encore être optimisés."
        )

    elif tone == "neutre":
        analysis["summary"] = (
            "Ton état mental montre un équilibre fragile. "
            "Certaines tensions ou fatigues semblent influencer ton bien-être. "
            "Ce n’est pas alarmant, mais cela mérite de l’attention."
        )

    else:
        analysis["summary"] = (
            "Ton état actuel montre plusieurs signes de surcharge émotionnelle. "
            "Tu traverses probablement une période difficile où ton énergie mentale est affaiblie. "
            "Il est important de ralentir et de prendre soin de toi."
        )

    # 💪 ANALYSE CONTEXTUELLE (combinaisons)
    insights = []

    if stress >= 60 and anxiety >= 60:
        insights.append("Tu sembles vivre une période de forte pression mentale et d’inquiétude persistante.")

    if sleep < 40:
        insights.append("Ton sommeil semble fortement perturbé, ce qui peut amplifier ton stress et ton humeur.")

    if mood < 40:
        insights.append("Ton humeur indique une baisse émotionnelle importante en ce moment.")

    if motivation < 40:
        insights.append("Tu sembles avoir une perte d’élan ou de motivation dans tes actions quotidiennes.")

    if social < 40:
        insights.append("Tu pourrais ressentir un certain isolement émotionnel ou social.")

    analysis["insights"] = insights

    # 💡 CONSEILS INTELLIGENTS (plus humains)
    tips = []

    if stress >= 60:
        tips.append("Essaie de réduire la surcharge mentale en simplifiant tes priorités quotidiennes.")

    if anxiety >= 60:
        tips.append("Prends du recul sur tes pensées anxieuses et concentre-toi sur ce que tu contrôles.")

    if sleep < 40:
        tips.append("Essaie de stabiliser ton rythme de sommeil (heure fixe, moins d’écrans).")

    if mood < 40:
        tips.append("Fais des activités simples qui te procurent un minimum de plaisir.")

    if motivation < 40:
        tips.append("Commence par de petites actions pour relancer progressivement ton énergie.")

    analysis["tips"] = tips

    # ⚠️ MESSAGE HUMAIN
    if global_score < 40:
        analysis["warning"] = (
            "⚠️ Tu sembles traverser une période difficile. "
            "Ce n’est pas une faiblesse, mais un signal important pour ralentir et te recentrer."
        )
    else:
        analysis["warning"] = None

    # 🧠 PROFIL FINAL
    analysis["profile"] = profile

    return analysis