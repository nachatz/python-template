from project_template.engine import Serializer

post = Serializer.make_request()
Serializer.update_post(post=post)
Serializer.pretty_print(post=post)
