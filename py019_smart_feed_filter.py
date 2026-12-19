posts = [
    "Technology",
    "Comedy",
    "TECHNOLOGY",
    "Education",
    "technology",
    "Sports",
    "EDUCATION"
]

def filter_feed(posts, category ="Technology"):
    return [post for post in posts if post.lower()== category.lower()]
    
print(filter_feed(posts, "education"))
print(filter_feed(posts))
