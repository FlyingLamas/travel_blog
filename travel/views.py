from django.shortcuts import render

# Create your views here.

posts_data = [
    {
        "slug": "living-with-the-nuns-of-ladakh",    
        "title": "Heartwarming & Heartbreaking: Living With The Nuns of Ladakh.",
        "author": "Pranav",
        "date": "2025-09-01",
        "content": "On a sunny afternoon, I sit on the steps outside my room, gazing at the bare, "
                    "brown mountains and their snow-clad peaks. I’m lost in thought when four kids, wearing "
                    "maroon sweaters and warm stockings, their heads shaved off, come and sit next to me. "
                    "Word has gotten around that I speak Hindi, and the curious ones have come to check for "
                    "themselves. On first glance they look like young boys from the village, so I ask Aap sab "
                    "bhai hain? (Are you brothers?). They solemnly nod no, point towards the nunnery, and "
                    "tell me they are nuns. ",
        "image": "travel/images/ladakh.jpg"
    },
    {
        "slug": "te-aroha-dhanachauli",
        "title": "Te Aroha Dhanachuli: Under The Yellow Rooftops.",
        "author": "Pranav",
        "date": "2025-08-01",
        "content": "Every stone in Kumaon has a story. It speaks of the fierce spirit of the Kumaoni"
                    "people during India’s freedom struggle. It carries the whiff of tea gardens that once" 
                    "flourished on this land. It looks humbly upon mighty Himalayan peaks that sit in the distance."
                    "This is the story of some such stones, erected by Sumant Batra back in the nineties."
                    "Stones that became my abode for a rainy July weekend."
                    "His love affair with travel started while he was still a child. Much like anyone who’s "
                    "travelled in Kumaon, he was captivated by the charm of the lower Himalayas of Uttarakhand."
                    "In his late twenties, he fell in love with the small, obscure village of Dhanachuli."
                    "There were terraced valleys here. Verdant mountain slopes covered with apple orchards,"
                    "forests of pine and rhododendron, gushing rivers, small streams and waterfalls, and no "
                    "development or tourism infrastructure to speak of. The locals were friendly, nay, full of "
                    "warmth, and the food was delicious. Who wouldn’t fall in love?",
        "image": "travel/images/dhanachuli.jpg"
    }
]


from django.http import HttpResponse


def homepage(request):
    return render(request, "travel/index.html")


def all_posts(request):
    return render(request, "travel/all_posts.html", {
        "all_posts": posts_data,
    })


def single_post(request, slug):
    identified_post = next(post for post in posts_data if post["slug"] == slug)
    return render(request, "travel/single_post.html", {
        "post" : identified_post
    })




