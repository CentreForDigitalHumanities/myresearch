from django.dispatch import Signal, receiver

from cdh.mail.utils import send_template_email
from django.contrib.auth import get_user_model
from django.conf import settings

from main.models import MRGroups
from myresearch.settings.utils import discover

submission_signal = Signal()


def send_email_wrapper(*args, **kwargs):
    """
    A wrapper that injects some context and appends the Portaldev email
    to the recipients list for testing and acceptation.
    """
    recipient_list = kwargs.pop("recipient_list", [])
    if settings.EMAIL_ACCEPTATION_WARNING:
        recipient_list.append("portaldev.gw@uu.nl")
    plain_context = kwargs.pop("plain_context", {})
    plain_context["EMAIL_ACCEPTATION_WARNING"] = settings.EMAIL_ACCEPTATION_WARNING
    html_context = kwargs.pop("html_context", {})
    html_context["EMAIL_ACCEPTATION_WARNING"] = settings.EMAIL_ACCEPTATION_WARNING
    return send_template_email(
        *args,
        **kwargs,
        recipient_list=recipient_list,
        plain_context=plain_context,
        html_context=html_context,
    )


@receiver(submission_signal)
def send_submission_notification(sender, **kwargs):
    study = sender
    print("jo!")
    study_url = f"{discover('BASE_URL', 'http://localhost:5000/')}/studies/{study.pk}"
    send_email_wrapper(
        recipient_list=[
            user.email
            for user in get_user_model().objects.filter(
                groups__name__in=[MRGroups.PRIVACY_OFFICER]
            )
        ],
        subject=f"MyResearch - Study {study.reference} submitted",
        template_context={
            "study": study,
            "study_url": study_url,
        },
        html_template="research/email/submission_notification.html",
        plain_template="research/email/submission_notification.txt",
    )
