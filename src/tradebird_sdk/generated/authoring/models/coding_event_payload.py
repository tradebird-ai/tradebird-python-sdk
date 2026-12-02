from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.authoring_preparation_stage import AuthoringPreparationStage
from ..models.coding_event_payload_topic import CodingEventPayloadTopic
from ..models.coding_event_payload_workflow import CodingEventPayloadWorkflow
from ..models.coding_model import CodingModel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coding_attachment import CodingAttachment
    from ..models.coding_question_answer import CodingQuestionAnswer
    from ..models.coding_question_option import CodingQuestionOption
    from ..models.coding_reference import CodingReference
    from ..models.coding_tool_detail import CodingToolDetail
    from ..models.work_setup_handoff import WorkSetupHandoff


T = TypeVar("T", bound="CodingEventPayload")


@_attrs_define
class CodingEventPayload:
    """
    Attributes:
        setup_handoff (WorkSetupHandoff | Unset):
        connection_setup_id (UUID | Unset): Server-created connection setup. Resolve through the normal authorized setup
            UI; completion is verified by the backend.
        workflow (CodingEventPayloadWorkflow | Unset):
        topic (CodingEventPayloadTopic | Unset):
        multiple (bool | Unset):
        options (list[CodingQuestionOption] | Unset):
        plan_approved (bool | Unset): Server-recorded explicit approval of this exact plan question. Never grants
            publication or commercial-action authority.
        origin_conversation_id (UUID | Unset):
        answers (list[CodingQuestionAnswer] | Unset): Complete question group submitted atomically. Unanswered entries
            remain explicit when the user replies conversationally.
        attachments (list[CodingAttachment] | Unset):
        model (CodingModel | Unset):
        references (list[CodingReference] | Unset):
        tool (CodingToolDetail | Unset):
        test_job_id (UUID | Unset): Durable project test receipt; resolve through the authorized project job API.
        agent_run_id (UUID | Unset): The agent run ID for the test referenced by this event. Use it to read the run and
            its available result.
        stage (AuthoringPreparationStage | Unset):
        message_id (str | Unset): Stable native message identity for grouping streamed assistant text.
        delta (bool | Unset): Text is an append-only fragment of the identified message.
        text (str | Unset):
        question_id (str | Unset):
        choices (list[str] | Unset):
        snapshot_id (UUID | Unset):
        command_id (UUID | Unset):
        state (str | Unset):
    """

    setup_handoff: WorkSetupHandoff | Unset = UNSET
    connection_setup_id: UUID | Unset = UNSET
    workflow: CodingEventPayloadWorkflow | Unset = UNSET
    topic: CodingEventPayloadTopic | Unset = UNSET
    multiple: bool | Unset = UNSET
    options: list[CodingQuestionOption] | Unset = UNSET
    plan_approved: bool | Unset = UNSET
    origin_conversation_id: UUID | Unset = UNSET
    answers: list[CodingQuestionAnswer] | Unset = UNSET
    attachments: list[CodingAttachment] | Unset = UNSET
    model: CodingModel | Unset = UNSET
    references: list[CodingReference] | Unset = UNSET
    tool: CodingToolDetail | Unset = UNSET
    test_job_id: UUID | Unset = UNSET
    agent_run_id: UUID | Unset = UNSET
    stage: AuthoringPreparationStage | Unset = UNSET
    message_id: str | Unset = UNSET
    delta: bool | Unset = UNSET
    text: str | Unset = UNSET
    question_id: str | Unset = UNSET
    choices: list[str] | Unset = UNSET
    snapshot_id: UUID | Unset = UNSET
    command_id: UUID | Unset = UNSET
    state: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        setup_handoff: dict[str, Any] | Unset = UNSET
        if not isinstance(self.setup_handoff, Unset):
            setup_handoff = self.setup_handoff.to_dict()

        connection_setup_id: str | Unset = UNSET
        if not isinstance(self.connection_setup_id, Unset):
            connection_setup_id = str(self.connection_setup_id)

        workflow: str | Unset = UNSET
        if not isinstance(self.workflow, Unset):
            workflow = self.workflow.value

        topic: str | Unset = UNSET
        if not isinstance(self.topic, Unset):
            topic = self.topic.value

        multiple = self.multiple

        options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = []
            for options_item_data in self.options:
                options_item = options_item_data.to_dict()
                options.append(options_item)

        plan_approved = self.plan_approved

        origin_conversation_id: str | Unset = UNSET
        if not isinstance(self.origin_conversation_id, Unset):
            origin_conversation_id = str(self.origin_conversation_id)

        answers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.answers, Unset):
            answers = []
            for answers_item_data in self.answers:
                answers_item = answers_item_data.to_dict()
                answers.append(answers_item)

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        model: str | Unset = UNSET
        if not isinstance(self.model, Unset):
            model = self.model.value

        references: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.references, Unset):
            references = []
            for references_item_data in self.references:
                references_item = references_item_data.to_dict()
                references.append(references_item)

        tool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tool, Unset):
            tool = self.tool.to_dict()

        test_job_id: str | Unset = UNSET
        if not isinstance(self.test_job_id, Unset):
            test_job_id = str(self.test_job_id)

        agent_run_id: str | Unset = UNSET
        if not isinstance(self.agent_run_id, Unset):
            agent_run_id = str(self.agent_run_id)

        stage: str | Unset = UNSET
        if not isinstance(self.stage, Unset):
            stage = self.stage.value

        message_id = self.message_id

        delta = self.delta

        text = self.text

        question_id = self.question_id

        choices: list[str] | Unset = UNSET
        if not isinstance(self.choices, Unset):
            choices = self.choices

        snapshot_id: str | Unset = UNSET
        if not isinstance(self.snapshot_id, Unset):
            snapshot_id = str(self.snapshot_id)

        command_id: str | Unset = UNSET
        if not isinstance(self.command_id, Unset):
            command_id = str(self.command_id)

        state = self.state

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if setup_handoff is not UNSET:
            field_dict["setup_handoff"] = setup_handoff
        if connection_setup_id is not UNSET:
            field_dict["connection_setup_id"] = connection_setup_id
        if workflow is not UNSET:
            field_dict["workflow"] = workflow
        if topic is not UNSET:
            field_dict["topic"] = topic
        if multiple is not UNSET:
            field_dict["multiple"] = multiple
        if options is not UNSET:
            field_dict["options"] = options
        if plan_approved is not UNSET:
            field_dict["plan_approved"] = plan_approved
        if origin_conversation_id is not UNSET:
            field_dict["origin_conversation_id"] = origin_conversation_id
        if answers is not UNSET:
            field_dict["answers"] = answers
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if model is not UNSET:
            field_dict["model"] = model
        if references is not UNSET:
            field_dict["references"] = references
        if tool is not UNSET:
            field_dict["tool"] = tool
        if test_job_id is not UNSET:
            field_dict["test_job_id"] = test_job_id
        if agent_run_id is not UNSET:
            field_dict["agent_run_id"] = agent_run_id
        if stage is not UNSET:
            field_dict["stage"] = stage
        if message_id is not UNSET:
            field_dict["message_id"] = message_id
        if delta is not UNSET:
            field_dict["delta"] = delta
        if text is not UNSET:
            field_dict["text"] = text
        if question_id is not UNSET:
            field_dict["question_id"] = question_id
        if choices is not UNSET:
            field_dict["choices"] = choices
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if command_id is not UNSET:
            field_dict["command_id"] = command_id
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coding_attachment import CodingAttachment  # noqa: PLC0415
        from ..models.coding_question_answer import CodingQuestionAnswer  # noqa: PLC0415
        from ..models.coding_question_option import CodingQuestionOption  # noqa: PLC0415
        from ..models.coding_reference import CodingReference  # noqa: PLC0415
        from ..models.coding_tool_detail import CodingToolDetail  # noqa: PLC0415
        from ..models.work_setup_handoff import WorkSetupHandoff  # noqa: PLC0415

        d = dict(src_dict)
        _setup_handoff = d.pop("setup_handoff", UNSET)
        setup_handoff: WorkSetupHandoff | Unset
        if isinstance(_setup_handoff, Unset):
            setup_handoff = UNSET
        else:
            setup_handoff = WorkSetupHandoff.from_dict(_setup_handoff)

        _connection_setup_id = d.pop("connection_setup_id", UNSET)
        connection_setup_id: UUID | Unset
        if isinstance(_connection_setup_id, Unset):
            connection_setup_id = UNSET
        else:
            connection_setup_id = UUID(_connection_setup_id)

        _workflow = d.pop("workflow", UNSET)
        workflow: CodingEventPayloadWorkflow | Unset
        if isinstance(_workflow, Unset):
            workflow = UNSET
        else:
            workflow = CodingEventPayloadWorkflow(_workflow)

        _topic = d.pop("topic", UNSET)
        topic: CodingEventPayloadTopic | Unset
        if isinstance(_topic, Unset):
            topic = UNSET
        else:
            topic = CodingEventPayloadTopic(_topic)

        multiple = d.pop("multiple", UNSET)

        _options = d.pop("options", UNSET)
        options: list[CodingQuestionOption] | Unset = UNSET
        if _options is not UNSET:
            options = []
            for options_item_data in _options:
                options_item = CodingQuestionOption.from_dict(options_item_data)

                options.append(options_item)

        plan_approved = d.pop("plan_approved", UNSET)

        _origin_conversation_id = d.pop("origin_conversation_id", UNSET)
        origin_conversation_id: UUID | Unset
        if isinstance(_origin_conversation_id, Unset):
            origin_conversation_id = UNSET
        else:
            origin_conversation_id = UUID(_origin_conversation_id)

        _answers = d.pop("answers", UNSET)
        answers: list[CodingQuestionAnswer] | Unset = UNSET
        if _answers is not UNSET:
            answers = []
            for answers_item_data in _answers:
                answers_item = CodingQuestionAnswer.from_dict(answers_item_data)

                answers.append(answers_item)

        _attachments = d.pop("attachments", UNSET)
        attachments: list[CodingAttachment] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = CodingAttachment.from_dict(attachments_item_data)

                attachments.append(attachments_item)

        _model = d.pop("model", UNSET)
        model: CodingModel | Unset
        if isinstance(_model, Unset):
            model = UNSET
        else:
            model = CodingModel(_model)

        _references = d.pop("references", UNSET)
        references: list[CodingReference] | Unset = UNSET
        if _references is not UNSET:
            references = []
            for references_item_data in _references:
                references_item = CodingReference.from_dict(references_item_data)

                references.append(references_item)

        _tool = d.pop("tool", UNSET)
        tool: CodingToolDetail | Unset
        if isinstance(_tool, Unset):
            tool = UNSET
        else:
            tool = CodingToolDetail.from_dict(_tool)

        _test_job_id = d.pop("test_job_id", UNSET)
        test_job_id: UUID | Unset
        if isinstance(_test_job_id, Unset):
            test_job_id = UNSET
        else:
            test_job_id = UUID(_test_job_id)

        _agent_run_id = d.pop("agent_run_id", UNSET)
        agent_run_id: UUID | Unset
        if isinstance(_agent_run_id, Unset):
            agent_run_id = UNSET
        else:
            agent_run_id = UUID(_agent_run_id)

        _stage = d.pop("stage", UNSET)
        stage: AuthoringPreparationStage | Unset
        if isinstance(_stage, Unset):
            stage = UNSET
        else:
            stage = AuthoringPreparationStage(_stage)

        message_id = d.pop("message_id", UNSET)

        delta = d.pop("delta", UNSET)

        text = d.pop("text", UNSET)

        question_id = d.pop("question_id", UNSET)

        choices = cast(list[str], d.pop("choices", UNSET))

        _snapshot_id = d.pop("snapshot_id", UNSET)
        snapshot_id: UUID | Unset
        if isinstance(_snapshot_id, Unset):
            snapshot_id = UNSET
        else:
            snapshot_id = UUID(_snapshot_id)

        _command_id = d.pop("command_id", UNSET)
        command_id: UUID | Unset
        if isinstance(_command_id, Unset):
            command_id = UNSET
        else:
            command_id = UUID(_command_id)

        state = d.pop("state", UNSET)

        coding_event_payload = cls(
            setup_handoff=setup_handoff,
            connection_setup_id=connection_setup_id,
            workflow=workflow,
            topic=topic,
            multiple=multiple,
            options=options,
            plan_approved=plan_approved,
            origin_conversation_id=origin_conversation_id,
            answers=answers,
            attachments=attachments,
            model=model,
            references=references,
            tool=tool,
            test_job_id=test_job_id,
            agent_run_id=agent_run_id,
            stage=stage,
            message_id=message_id,
            delta=delta,
            text=text,
            question_id=question_id,
            choices=choices,
            snapshot_id=snapshot_id,
            command_id=command_id,
            state=state,
        )

        return coding_event_payload
