posts = [
    "Technology",
    "Comedy",
    "Education",
    "Technology",
    "Sports"
]
def filter_feed(posts, category = "Technology"):
    result = []
    for i in posts:
        if i == category:
            result.append(i)
    return result
        
print(filter_feed(posts))
print(filter_feed(posts, "Education"))
print(filter_feed(posts, category="Music"))
    
