posts = [
    "Technology",
    "Gaming",
    "Education",
    "Comedy",
    "GAMING",
    "Science"
]

blocked = ["gaming", "comedy"]

def filter_content(posts, blocked):
      blocked_lower = [block.lower() for block in blocked]
      return [post for post in posts if post.lower() not in blocked_lower]


print(filter_content(posts, blocked))   
