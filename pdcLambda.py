def lambda_handler(event, context):
    name = "Guest"

    if event.get('queryStringParameters'):
        name = event['queryStringParameters'].get('name','Guest')

    return {
      'statusCode':200,
      'body':f"Hello {name}, Serverless working!"
    }