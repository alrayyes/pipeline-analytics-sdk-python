from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TokenReplacement")



@_attrs_define
class TokenReplacement:
    """ 
        Attributes:
            repo_id (str):
            identifier (str):  Example: alrayyes/pipeline-analytics.
            replaced (bool): False when the repository kept its old token.
            reason (str | Unset): Why the repository kept its old token: the forge's error, with the token redacted. Absent
                when replaced.
     """

    repo_id: str
    identifier: str
    replaced: bool
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        repo_id = self.repo_id

        identifier = self.identifier

        replaced = self.replaced

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "repoId": repo_id,
            "identifier": identifier,
            "replaced": replaced,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repo_id = d.pop("repoId")

        identifier = d.pop("identifier")

        replaced = d.pop("replaced")

        reason = d.pop("reason", UNSET)

        token_replacement = cls(
            repo_id=repo_id,
            identifier=identifier,
            replaced=replaced,
            reason=reason,
        )


        token_replacement.additional_properties = d
        return token_replacement

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
