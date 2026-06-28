from typing import Any

from app.integrations.buffer.client import BufferAPIError, BufferClient
from app.integrations.buffer.schemas import BufferCreateIdeaRequest, BufferCreatePostRequest


ACCOUNT_QUERY = """
query BufferAccount {
  account {
    id
    email
    name
    organizations {
      id
      name
    }
  }
}
"""

CHANNELS_QUERY = """
query BufferChannels($input: ChannelsInput!) {
  channels(input: $input) {
    id
    name
    displayName
    service
    avatar
    isQueuePaused
    isDisconnected
    isLocked
    externalLink
  }
}
"""

CREATE_POST_MUTATION = """
mutation CreateBufferPost($input: CreatePostInput!) {
  createPost(input: $input) {
    ... on PostActionSuccess {
      post {
        id
        text
        dueAt
        status
        channelId
        assets {
          id
          mimeType
        }
      }
    }
    ... on MutationError {
      message
    }
  }
}
"""

CREATE_IDEA_MUTATION = """
mutation CreateBufferIdea($input: CreateIdeaInput!) {
  createIdea(input: $input) {
    ... on Idea {
      id
      organizationId
      content {
        title
        text
        aiAssisted
        services
      }
    }
    ... on MutationError {
      message
    }
  }
}
"""


def get_account() -> dict[str, Any]:
    return BufferClient().execute(ACCOUNT_QUERY)["account"]


def list_channels(organization_id: str, *, instagram_only: bool = False) -> list[dict[str, Any]]:
    data = BufferClient().execute(CHANNELS_QUERY, {"input": {"organizationId": organization_id}})
    channels: list[dict[str, Any]] = data["channels"]
    if instagram_only:
        channels = [channel for channel in channels if channel.get("service") == "instagram"]
    return channels


def create_post(request: BufferCreatePostRequest) -> dict[str, Any]:
    input_data = _post_input(request)
    data = BufferClient().execute(CREATE_POST_MUTATION, {"input": input_data})
    payload = data["createPost"]
    _raise_mutation_error(payload, "Buffer could not create the post")
    return payload["post"]


def create_idea(request: BufferCreateIdeaRequest) -> dict[str, Any]:
    input_data = {
        "organizationId": request.organization_id,
        "content": {
            "title": request.title,
            "text": request.text,
            "aiAssisted": request.ai_assisted,
            "services": request.services,
        },
    }
    data = BufferClient().execute(CREATE_IDEA_MUTATION, {"input": input_data})
    payload = data["createIdea"]
    _raise_mutation_error(payload, "Buffer could not create the idea")
    return payload


def _post_input(request: BufferCreatePostRequest) -> dict[str, Any]:
    input_data: dict[str, Any] = {
        "text": request.text,
        "channelId": request.channel_id,
        "schedulingType": "automatic",
        "mode": request.mode,
        "saveToDraft": request.save_to_draft,
        "metadata": {
            "instagram": {
                "type": request.instagram_post_type,
                "firstComment": request.instagram_first_comment,
                "shouldShareToFeed": request.instagram_should_share_to_feed,
            }
        },
    }

    if request.mode == "customScheduled":
        if request.due_at is None:
            raise BufferAPIError("due_at is required when mode is customScheduled")
        input_data["dueAt"] = request.due_at.isoformat().replace("+00:00", "Z")

    if request.assets:
        input_data["assets"] = [_asset_input(asset.model_dump(mode="json")) for asset in request.assets]

    return input_data


def _asset_input(asset: dict[str, Any]) -> dict[str, Any]:
    if asset["type"] == "video":
        video: dict[str, Any] = {"url": asset["url"]}
        if asset.get("thumbnail_url"):
            video["thumbnailUrl"] = asset["thumbnail_url"]
        return {"video": video}

    image: dict[str, Any] = {"url": asset["url"]}
    if asset.get("alt_text"):
        image["metadata"] = {"altText": asset["alt_text"]}
    return {"image": image}


def _raise_mutation_error(payload: dict[str, Any], fallback: str) -> None:
    if "message" in payload:
        raise BufferAPIError(payload.get("message") or fallback, payload=payload)
