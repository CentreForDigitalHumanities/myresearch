from graphene import List, Mutation, NonNull, ResolveInfo, Boolean
from graphene_django.types import ErrorType

from form.services.form_evaluator import FormEvaluator
from form.models.responses import UserFormSubmission
from form.mutations.utils.inputs import UserFormInput
from main.models import User
from form.services.update_submission import update_submission
from form.mutations.utils.inputs import UserFormInput
from research.models.study import Study
from research.models.reviews import StatusChange, SubmissionStatus
from research.notifications import submission_signal


class UpdateUserFormSubmission(Mutation):
    class Arguments:
        user_form_input = UserFormInput(required=True)
        finalize = Boolean(
            default_value=False,
            description="If true, the status of the study will change to SUBMITTED.",
        )

    ok = Boolean(required=True)
    errors = List(NonNull(ErrorType), required=True)

    @classmethod
    def mutate(
        cls,
        root: None,
        info: ResolveInfo,
        user_form_input: UserFormInput,
        finalize: bool,
    ):
        user: User = info.context.user

        try:
            submission, errors = update_submission(user, user_form_input, finalize)
        except Exception as e:
            error = ErrorType(
                field="responses",
                messages=[str(e)],
            )
            return cls(ok=False, errors=[error])

        # If there were validation errors, return them
        if errors:
            return cls(ok=False, errors=errors)

        study: Study = submission.study  # type: ignore

        if finalize:
            delete_hidden_answers(submission)
            StatusChange.objects.create(
                status=SubmissionStatus.SUBMITTED,
                study_id=study.pk,
                created_by=user,
            )

            submission_signal.send(study)

        return cls(ok=True, errors=[])  # type: ignore


def delete_hidden_answers(submission: UserFormSubmission):
    """
    Helper function that checks if there are answers to questions that are not
    visible and deletes these. Gets called when a user finalizes a submission.
    """

    evaluator = FormEvaluator(submission)

    responses = submission.responses.all()

    for response in responses:
        if not evaluator.is_question_visible(response.question, response.repeat_index):
            response.delete()
