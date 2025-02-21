
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.utils import timezone

from .question import Question


class SubmissionStatus(models.TextChoices):
    WAITING_EVALUATION = 'WE', _('Waiting Evaluation')
    FAIL = 'FL', _('Fail')
    SUCCESS = 'SC', _('Success')


class Submission(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.BinaryField()
    file_name = models.CharField(max_length=128)
    status = models.TextField(
        max_length=2,
        choices=SubmissionStatus.choices,
        default=SubmissionStatus.WAITING_EVALUATION
    )
    created_at = models.DateTimeField(default=timezone.now)
    report_json = models.TextField(blank=True)

    class Meta:
        ordering = ['-created_at']

    @classmethod
    def solved_by_user(cls, question: Question, user: User) -> bool:
        """ check if a user has solved a question """
        try:
            """
            ## INVESTIGAR: 
            Traceback (most recent call last):                                                                                        File "/home/filipe/venvs/testr/lib/python3.10/site-packages/django/db/models/fields/__init__.py", line 2117, in get_prep_value                                                                                                                    return int(value)                                                                                                   TypeError: int() argument must be a string, a bytes-like object or a real number, not 'SimpleLazyObject'                                                                                                                                        The above exception was the direct cause of the following exception:                                                                                                                                                                            Traceback (most recent call last):                                                                                        File "/home/filipe/venvs/testr/lib/python3.10/site-packages/django/core/handlers/exception.py", line 55, in inner         response = get_response(request)                                                                                      File "/home/filipe/venvs/testr/lib/python3.10/site-packages/django/core/handlers/base.py", line 197, in _get_response     response = wrapped_callback(request, *callback_args, **callback_kwargs)                                               File "/home/filipe/venvs/testr/lib/python3.10/site-packages/django/views/generic/base.py", line 104, in view              return self.dispatch(request, *args, **kwargs)                                                                        File "/home/filipe/venvs/testr/lib/python3.10/site-packages/django/views/generic/base.py", line 143, in dispatch          return handler(request, *args, **kwargs)                                                                              File "/home/filipe/venvs/testr/lib/python3.10/site-packages/django/views/generic/detail.py", line 109, in get             context = self.get_context_data(object=self.object)                                                                   File "/home/filipe/workspace/testr/testr/views/question.py", line 121, in get_context_data                                context['solved'] = Submission.solved_by_user(
              File "/home/filipe/workspace/testr/testr/models/submission.py", line 36, in solved_by_user                                succs = Submission.objects.filter(
                File "/home/filipe/venvs/testr/lib/python3.10/site-packages/django/db/models/manager.py", line 87, in manager_method
                    return getattr(self.get_queryset(), name)(*args, **kwargs)                                                            File "/home/filipe/venvs/testr/lib/python3.10/site-packages/django/db/models/query.py", line 1476, in filter
            """

            succs = Submission.objects.filter(
                student=user,
                question=question,
                status=SubmissionStatus.SUCCESS
            )

            return succs.count() > 0
        except:
            return False

    def status_label(self):
        return SubmissionStatus(self.status).label

    def __str__(self):
        return f"{self.student.username} - question '{self.question.name}' - file '{self.file_name}'"
