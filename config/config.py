import yaml
from os import environ, path, getcwd


def get_config(config_path):
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


config = get_config(path.join(getcwd(), 'config.yaml'))

REDIS_HOST = str(environ.get('REDIS_HOST', config.get('REDIS_HOST', '')))
REDIS_PORT = int(environ.get('REDIS_PORT', config.get('REDIS_PORT', '6379')))
REDIS_PASSWORD = environ.get('REDIS_PASSWORD', config.get('REDIS_PASSWORD', None))

MONGO_HOST = environ.get('MONGO_HOST', config.get('MONGO_HOST'))
MONGO_PORT = int(environ.get('MONGO_PORT', config.get('MONGO_PORT', '27017')))
MONGO_USERNAME = environ.get('MONGO_USERNAME', config.get('MONGO_USERNAME'))
MONGO_PASSWORD = environ.get('MONGO_PASSWORD', config.get('MONGO_PASSWORD'))
MONGO_DATABASE_NAME = environ.get('MONGO_DATABASE_NAME', config.get('MONGO_DATABASE_NAME'))

CELERY_PARSE_QUEUE_NAME = environ.get('CELERY_PARSE_QUEUE_NAME',
                                      config.get('CELERY_PARSE_QUEUE_NAME', 'LINK_PARSE_QUEUE'))
CELERY_PARSE_TASK_FUNCTION_NAME = environ.get('CELERY_PARSE_TASK_FUNCTION_NAME',
                                              config.get('CELERY_PARSE_TASK_FUNCTION_NAME',
                                                         'module.leech.adaptors.parser.execute_parse_link'))
