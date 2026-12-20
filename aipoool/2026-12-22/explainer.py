EXPLAINERS = [{
 "id": "k1222", "when": "2026-12-22T08:30:00", "tag": "AI EXPLAINED",
 "title": "How recommendation\nsystems work",
 "scenes": [
  {"type": "title", "sub": "Why your apps seem to know you",
   "say": "How does an app know what you want to watch or buy next? That's a recommendation system."},
  {"type": "pipeline", "heading": "Signals in, a list out",
   "inputs": ["What you clicked", "What you bought", "What others liked"], "core": "Recommender", "outputs": ["Your ranked list"],
   "say": "It learns from signals: what you clicked, what you bought, and what similar people liked. Then it turns them into a ranked list just for you."},
  {"type": "compare", "heading": "Two classic methods",
   "left": {"title": "Content-based", "points": ["Looks at item features", "Similar to what you liked", "Works with little data"]},
   "right": {"title": "Collaborative", "points": ["Looks at people's behaviour", "Similar users, similar taste", "Finds surprising picks"]},
   "say": "There are two classic methods. Content-based filtering suggests items similar to ones you liked. Collaborative filtering finds people with similar taste, and recommends what they enjoyed."},
  {"type": "stats", "heading": "From billions to a handful",
   "items": [["Billions", "videos in the catalogue"], ["100s", "candidates kept"], ["~10", "shown to you"]],
   "source": "Google for Developers: recommendation systems",
   "say": "Scale is the challenge. In Google's YouTube example, billions of videos are narrowed to hundreds of candidates, and only about ten are shown to you."},
  {"type": "stack", "heading": "Three stages",
   "layers": [["Candidate generation", "fast, wide net"], ["Scoring", "precise model ranks"], ["Re-ranking", "freshness, variety, fairness"]],
   "say": "That takes three stages. Candidate generation casts a fast, wide net. Scoring ranks them with a more precise model. Re-ranking adds rules for freshness, variety and fairness."},
  {"type": "bars", "heading": "Match scores for one shopper",
   "items": [["Running shoes", 92], ["Water bottle", 78], ["Yoga mat", 64], ["Winter coat", 31]], "unit": "%",
   "note": "illustrative example",
   "say": "Scoring gives each item a match score, like ninety-two percent for running shoes, and just thirty-one for a winter coat."},
  {"type": "list", "heading": "Four tips for businesses",
   "items": ["Start with clean data", "Plan for brand-new users", "Mix in fresh, varied picks", "Test changes with A/B tests"],
   "say": "For businesses: start with clean data, plan for new users with no history, mix in fresh and varied picks, and test every change with A.B. tests."},
  {"type": "takeaway", "text": "The right item, for the right person, at the right moment.", "highlight": "right moment",
   "say": "In short, a recommender puts the right item in front of the right person, at the right moment."},
 ],
 "body": """Why do your apps seem to know exactly what you want next? That is a recommendation system at work.

It learns from signals: what you clicked, what you bought, and what people with similar taste liked. Then it turns them into a ranked list made just for you.

Two classic methods:
- Content-based filtering suggests items similar to ones you already liked, based on their features
- Collaborative filtering finds people with similar behaviour and recommends what they enjoyed

The hard part is scale. In Google's YouTube example, billions of videos are narrowed to hundreds of candidates, and only about ten are shown.

That happens in three stages:
1. Candidate generation casts a fast, wide net
2. Scoring ranks the candidates with a more precise model
3. Re-ranking adds rules for freshness, variety and fairness, and removes things you disliked

Four tips for businesses building one:
- Start with clean, well-labelled data
- Plan for brand-new users and products with no history yet
- Mix in fresh and varied picks, so people do not see the same things on repeat
- Test every change with A/B tests before rolling it out

The simple version: a good recommender puts the right item in front of the right person, at the right moment.""",
 "tags": "#AIExplained #RecommendationSystems #MachineLearning #Personalisation #Ecommerce",
}]
