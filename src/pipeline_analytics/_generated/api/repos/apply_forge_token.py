from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.apply_forge_token_response_200 import ApplyForgeTokenResponse200
from ...models.error import Error
from typing import cast



def _get_kwargs(
    token_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/forge-tokens/{token_id}/apply".format(token_id=quote(str(token_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ApplyForgeTokenResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = ApplyForgeTokenResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ApplyForgeTokenResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[ApplyForgeTokenResponse200 | Error]:
    """ Replace the token of tracked repositories with a saved one

     Session-only. Gives the saved token to every repository tracked on its forge and, for Forgejo, its
    instance. The forge is asked for each repository and its workflow runs with the token first, and one
    it refuses either for keeps its old token. Write permission isn't checked. Webhooks, webhook secrets
    and stored history are left alone. The next reconciliation uses the new token. A repository
    untracked while the request runs is left out of the results.

    Args:
        token_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplyForgeTokenResponse200 | Error]
     """


    kwargs = _get_kwargs(
        token_id=token_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    token_id: str,
    *,
    client: AuthenticatedClient,

) -> ApplyForgeTokenResponse200 | Error | None:
    """ Replace the token of tracked repositories with a saved one

     Session-only. Gives the saved token to every repository tracked on its forge and, for Forgejo, its
    instance. The forge is asked for each repository and its workflow runs with the token first, and one
    it refuses either for keeps its old token. Write permission isn't checked. Webhooks, webhook secrets
    and stored history are left alone. The next reconciliation uses the new token. A repository
    untracked while the request runs is left out of the results.

    Args:
        token_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplyForgeTokenResponse200 | Error
     """


    return sync_detailed(
        token_id=token_id,
client=client,

    ).parsed

async def asyncio_detailed(
    token_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[ApplyForgeTokenResponse200 | Error]:
    """ Replace the token of tracked repositories with a saved one

     Session-only. Gives the saved token to every repository tracked on its forge and, for Forgejo, its
    instance. The forge is asked for each repository and its workflow runs with the token first, and one
    it refuses either for keeps its old token. Write permission isn't checked. Webhooks, webhook secrets
    and stored history are left alone. The next reconciliation uses the new token. A repository
    untracked while the request runs is left out of the results.

    Args:
        token_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplyForgeTokenResponse200 | Error]
     """


    kwargs = _get_kwargs(
        token_id=token_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    token_id: str,
    *,
    client: AuthenticatedClient,

) -> ApplyForgeTokenResponse200 | Error | None:
    """ Replace the token of tracked repositories with a saved one

     Session-only. Gives the saved token to every repository tracked on its forge and, for Forgejo, its
    instance. The forge is asked for each repository and its workflow runs with the token first, and one
    it refuses either for keeps its old token. Write permission isn't checked. Webhooks, webhook secrets
    and stored history are left alone. The next reconciliation uses the new token. A repository
    untracked while the request runs is left out of the results.

    Args:
        token_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplyForgeTokenResponse200 | Error
     """


    return (await asyncio_detailed(
        token_id=token_id,
client=client,

    )).parsed
