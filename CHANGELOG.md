# Changelog

## [4.0.5](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v4.0.4...v4.0.5) (2026-12-02)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#177](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/177)) ([41e9fb1](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/41e9fb1c338b7155fe00933200a0a811bdd71279))

## [4.0.4](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v4.0.3...v4.0.4) (2026-12-02)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#173](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/173)) ([73a386e](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/73a386e251277b307f8bb7007bebda67f1c49932))

## [4.0.3](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v4.0.2...v4.0.3) (2026-12-01)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#167](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/167)) ([2a020f2](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/2a020f2eed4f30db325384c74675c0601808c065))

## [4.0.2](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v4.0.1...v4.0.2) (2026-12-01)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#161](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/161)) ([9721b13](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/9721b13ed4196172ee4db425078802b4ace960ed))

## [4.0.1](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v4.0.0...v4.0.1) (2026-12-01)


### Bug Fixes

* Bump httpx2 from 2.16.0 to 2.16.2 ([#151](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/151)) ([3b3b315](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/3b3b31521971cf88a26e49f740bff28c82ff96a1))
* Bump mkdocs-material from 9.8.1 to 9.8.2 ([#153](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/153)) ([b85f3d7](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/b85f3d713e00f67135126fe43d0fbd7a6e847c73))
* Bump ruff from 0.17.4 to 0.17.5 ([#150](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/150)) ([ce601d8](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/ce601d85bf9bd77f9b47bfc9a82775a5e7287492))
* Bump ruff from 0.17.5 to 0.17.6 ([#154](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/154)) ([4a2f0f8](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/4a2f0f83f434485c19f37a1be2c107be5ffd4ab0))

## [4.0.0](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.16...v4.0.0) (2026-11-12)


### ⚠ BREAKING CHANGES

* the client is built on httpx2. A caller that passes its own httpx_client or httpx_async_client must pass an httpx2.Client or httpx2.AsyncClient.

### Features

* move the SDK to httpx2 with openapi-python-client 0.30 ([#145](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/145)) ([80a53c0](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/80a53c0e2e188f7b845aef26eb3dd0a38ab86884))


### Bug Fixes

* Bump mkdocs-material from 9.8.0 to 9.8.1 ([#142](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/142)) ([c9ef5af](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/c9ef5af571c1ca33484c786c14086c2beca0e2bc))
* Bump ruff from 0.17.3 to 0.17.4 ([#143](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/143)) ([f982b1d](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/f982b1d85c47c2151a8281d35bdd764fa40ed89d))

## [3.0.16](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.15...v3.0.16) (2026-11-05)


### Bug Fixes

* Bump hatchling from 1.32.4 to 1.33.0 ([#131](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/131)) ([89b3c3a](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/89b3c3a5f104cae7069f3901e9d6c526c4e36a9f))
* Bump mkdocs-material from 9.7.7 to 9.8.0 ([#129](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/129)) ([41f15f3](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/41f15f3db6a8bcf3808d71253515333a79590eb0))
* Bump mkdocstrings[python] from 1.0.7 to 1.0.8 ([#127](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/127)) ([059952a](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/059952a18f10320a3b11df5d09ad09121e65cae1))
* Bump mutmut from 3.8.0 to 3.8.1 ([#136](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/136)) ([3e7c16a](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/3e7c16a0aa59919e99c0fbac8f00624e5dba41f3))
* Bump mypy from 2.4.0 to 2.4.1 ([#135](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/135)) ([edde463](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/edde46383ee9c4d23c742a2baff9a3575500515b))
* Bump pytest from 9.1.1 to 9.2.0 ([#133](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/133)) ([693034d](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/693034d6f968464d1fa31bd4e021cc3a1206454a))
* Bump ruff from 0.17.1 to 0.17.2 ([#125](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/125)) ([87003c5](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/87003c59ff5c2ed71527dc71f30a98128ddfc050))
* Bump ruff from 0.17.2 to 0.17.3 ([#134](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/134)) ([ea49d01](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/ea49d011b033bfe0b8cba06b89737d4410533300))
* Bump the uv group across 1 directory with 3 updates ([#130](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/130)) ([0022bcf](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/0022bcfc8253dbbc860174927654ffac5bccb4f8))
* keep the mutation job working on pytest 9.2 ([#138](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/138)) ([ea4d638](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/ea4d638feb4cedfea0dc09a0ebd0c4aa0d8e48fb))

## [3.0.15](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.14...v3.0.15) (2026-10-26)


### Bug Fixes

* Bump ruff from 0.17.0 to 0.17.1 ([#118](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/118)) ([e3c5960](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/e3c59607df1bac32435fad48a20db8ac093d025f))

## [3.0.14](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.13...v3.0.14) (2026-10-17)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#115](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/115)) ([08a4209](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/08a42099030d1f5585aacd00b168ca1cfb469eb3))

## [3.0.13](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.12...v3.0.13) (2026-10-17)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#113](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/113)) ([4e34f12](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/4e34f124bd00586fe185e1826c306f6980df913e))

## [3.0.12](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.11...v3.0.12) (2026-10-16)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#111](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/111)) ([968a5a4](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/968a5a4cda897f4476598062474d8ee7937303fd))

## [3.0.11](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.10...v3.0.11) (2026-10-16)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#109](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/109)) ([5395ee9](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/5395ee95a5e121e8193297cd88b120cf3646517d))

## [3.0.10](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.9...v3.0.10) (2026-10-15)


### Bug Fixes

* Bump mkdocstrings[python] from 1.0.6 to 1.0.7 ([#99](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/99)) ([f3d3ea8](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/f3d3ea8f6393f7654820f2e4689b8dc7dc8d6c47))
* Bump ruff from 0.16.10 to 0.17.0 ([#100](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/100)) ([f1e0b2a](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/f1e0b2a576deebacb9caa5f495fff41cdabcb3a9))
* regenerate client from updated pipeline-analytics spec ([#101](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/101)) ([d7cd830](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/d7cd830be51d437fdd2d7284679d9e2bda64b51b))

## [3.0.9](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.8...v3.0.9) (2026-10-15)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#94](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/94)) ([3426bff](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/3426bffa850b0153bd6d2a17321c07ab35a859a0))

## [3.0.8](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.7...v3.0.8) (2026-10-10)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#92](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/92)) ([75a4e1c](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/75a4e1c363149019e19a6633baf2d8df06c27604))

## [3.0.7](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.6...v3.0.7) (2026-10-10)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#90](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/90)) ([a209bff](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/a209bff3e7266e112d990db128e0544303b6dc5f))

## [3.0.6](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.5...v3.0.6) (2026-10-08)


### Bug Fixes

* Bump mypy from 2.3.1 to 2.4.0 ([#85](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/85)) ([07dad8a](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/07dad8a3138cf05812aceb441b2086f297dd5ccd))
* Bump ruff from 0.16.9 to 0.16.10 ([#84](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/84)) ([7a7ef4f](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/7a7ef4fa17e075eaf1e5db9512c425bef2cbf773))

## [3.0.5](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.4...v3.0.5) (2026-10-06)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#77](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/77)) ([59f06bd](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/59f06bd3dd00984e98009295098bc7b1d1e53984))

## [3.0.4](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.3...v3.0.4) (2026-10-06)


### Documentation

* keep ticket references out of public docs ([76da5e3](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/76da5e3ab88af6ba0d005f3e024aefb315c9c289))
* state why there is no token flow instead of citing a ticket ([60ae1ac](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/60ae1ac6db5cbfa20f72129d4b5e364dfd209976))

## [3.0.3](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.2...v3.0.3) (2026-10-05)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([b196dc1](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/b196dc1a3097ec8ff8a1634391cd9a4850be3139))
* regenerate client from updated pipeline-analytics spec ([33b8b22](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/33b8b22d7faf7f1494dba57bebef17364359aca4))

## [3.0.2](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.1...v3.0.2) (2026-10-05)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#68](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/68)) ([25bc703](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/25bc703831a464dc0d84b45ef5cf21d11f86ff73))

## [3.0.1](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v3.0.0...v3.0.1) (2026-10-05)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#66](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/66)) ([8a2a657](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/8a2a657b7e0948bb5cf6f6387b85a62254bc1a4e))

## [3.0.0](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.11...v3.0.0) (2026-10-05)


### ⚠ BREAKING CHANGES

* regenerate client from updated pipeline-analytics spec ([#63](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/63))

### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#63](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/63)) ([61c8d2a](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/61c8d2aeb0e9c93048b75837371587484be65eb9))
* regenerate client from updated pipeline-analytics spec ([#64](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/64)) ([ac2fd97](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/ac2fd9794e61da49f35a053fd24bf0382e23cfa4))

## [2.0.11](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.10...v2.0.11) (2026-10-05)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#61](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/61)) ([f3cebb9](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/f3cebb9d958066ad36147c88dff985a90dbb032e))

## [2.0.10](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.9...v2.0.10) (2026-10-03)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#59](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/59)) ([d7e3d90](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/d7e3d90b9cb83b204ba89ebafd4de70e5076cb4d))

## [2.0.9](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.8...v2.0.9) (2026-10-03)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#57](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/57)) ([330500f](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/330500fb6c3632d1fca32536eccd6e5cf295376e))

## [2.0.8](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.7...v2.0.8) (2026-10-03)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#55](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/55)) ([62b5e48](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/62b5e48bce6fa1315ed5da592e472f513394dabf))

## [2.0.7](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.6...v2.0.7) (2026-10-03)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#53](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/53)) ([a51e4cb](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/a51e4cb466c6bcba062d3a73129caab071f14ea0))

## [2.0.6](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.5...v2.0.6) (2026-10-03)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#51](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/51)) ([d0708ba](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/d0708baff2a1d4c072f6475b781d3227cda36b55))

## [2.0.5](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.4...v2.0.5) (2026-10-02)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#48](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/48)) ([105528c](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/105528c04eb94407d9a8032264cb8705bcdfa984))
* regenerate client from updated pipeline-analytics spec ([#50](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/50)) ([190421c](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/190421c3671680dac88631d47d5745e20421653c))

## [2.0.4](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.3...v2.0.4) (2026-10-02)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([925732e](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/925732ed0533dd756d96feffbb4f8d0fe912ebc3))
* regenerate client from updated pipeline-analytics spec ([9980995](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/9980995a5ec1a19ec76c9f18e51c30f9ef18c441))

## [2.0.3](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.2...v2.0.3) (2026-10-02)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#44](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/44)) ([24fda0d](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/24fda0d587e25ac973b44d76388e7f4016d47ed1))

## [2.0.2](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.1...v2.0.2) (2026-10-02)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#42](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/42)) ([80c2541](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/80c2541fb3c8858e867d77cf46aa232ba0e61dda))

## [2.0.1](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v2.0.0...v2.0.1) (2026-10-02)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([ba8c0fe](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/ba8c0fedfe8eb68c5df479e4516c52254248ba29))
* regenerate client from updated pipeline-analytics spec ([a8692fd](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/a8692fdd6a9994b624dccba7ad4ab0c2ac80726d))

## [2.0.0](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v1.0.4...v2.0.0) (2026-10-02)


### ⚠ BREAKING CHANGES

* regenerate client from updated pipeline-analytics spec ([#38](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/38))

### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#38](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/38)) ([2bc0fd1](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/2bc0fd1ea1218080a4ad4ae75f817f7d7eba6702))

## [1.0.4](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v1.0.3...v1.0.4) (2026-10-02)


### Bug Fixes

* Bump ruff from 0.16.8 to 0.16.9 ([#35](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/35)) ([5c8b07e](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/5c8b07e19cf556bd8a65dbdf05634761959bb5a0))
* regenerate client from updated pipeline-analytics spec ([#36](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/36)) ([1b8e8bd](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/1b8e8bd5631fc8c6effe29b4c7e341f353004720))

## [1.0.3](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v1.0.2...v1.0.3) (2026-09-26)


### Bug Fixes

* **deps:** use bun ecosystem for dependabot, not npm ([1cb35d8](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/1cb35d826c93c38c22ab8b62628edcc85d018089))
* **deps:** use bun ecosystem for dependabot, not npm ([e4b7ed7](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/e4b7ed7031aa0d06f77c77e7bd7c6b9a7c3db4e4)), closes [#30](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/30)

## [1.0.2](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v1.0.1...v1.0.2) (2026-09-26)


### Documentation

* add llms.txt for the published docs site ([30e09bc](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/30e09bc1e33e5f56b544f0231cf151f4694c8954))
* add llms.txt for the published docs site ([35732b1](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/35732b12b6092fcb811dc7f529ebe07f1e4f560c)), closes [#27](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/27)

## [1.0.1](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v1.0.0...v1.0.1) (2026-09-25)


### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#25](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/25)) ([e73863d](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/e73863dc4d637ff3ddd472093d51651f74e64c21))

## [1.0.0](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v0.1.2...v1.0.0) (2026-09-21)


### ⚠ BREAKING CHANGES

* regenerate client from updated pipeline-analytics spec ([#13](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/13))

### Bug Fixes

* regenerate client from updated pipeline-analytics spec ([#13](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/13)) ([63be86b](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/63be86b454ee389d647644910d398c01d6ee594d))

## [0.1.2](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v0.1.1...v0.1.2) (2026-09-19)


### Documentation

* publish generated API reference via mkdocs ([#11](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/11)) ([0bee1ac](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/0bee1ac328450d75d71b404e27dfe69179d504fb))

## [0.1.1](https://github.com/alrayyes/pipeline-analytics-sdk-python/compare/v0.1.0...v0.1.1) (2026-09-17)


### Bug Fixes

* **ci:** split Codecov upload out of the required test job ([#6](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/6)) ([852b983](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/852b983a340c1e62ad00445b7c94244b751bf20e))

## 0.1.0 (2026-09-17)


### Features

* bootstrap Python SDK generated from pipeline-analytics' OpenAPI spec ([87a708c](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/87a708c38b887f5acb6f07e943705f6cc215c785))


### Bug Fixes

* **ci:** auto-sync uv.lock on every release-please pull request ([#4](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/4)) ([b846780](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/b846780988b63eed8afb44e26653277a243c4fe6))
* **ci:** quote the autorelease if: condition ([#5](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/5)) ([424b805](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/424b8057dfb3420609d67bdb9a2d2454ff1a58df))
* regenerate the client from a clean tree instead of a ruff-touched one ([#3](https://github.com/alrayyes/pipeline-analytics-sdk-python/issues/3)) ([7dd064c](https://github.com/alrayyes/pipeline-analytics-sdk-python/commit/7dd064c9a0062a5657fc7e40aafc716ead3a6d93))
