from configurations import Configuration, values


class Unset(Configuration):
    SECRET_KEY = 'secret'


class Changed(Configuration):
    SECRET_KEY = 'secret'
    EMAIL_HOST = 'mail.example.com'


class FromEnvironment(Configuration):
    SECRET_KEY = 'secret'
    EMAIL_HOST = values.Value('localhost')


class UsesDefault(Configuration):
    SECRET_KEY = 'secret'

    @property
    def SERVER_EMAIL(self):
        return 'root@' + self.EMAIL_HOST
