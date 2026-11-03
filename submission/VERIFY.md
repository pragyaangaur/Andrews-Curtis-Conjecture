# Verification receipts

Every part file below was checked locally against the official manifest with the official verifier, exactly as the rules prescribe:

```
PYTHONPATH=upstream/competition/tools python3 -m verifier --manifest upstream/competition/tools/verifier/data/manifest.json --submission <file> --pretty
```

An exit code of 0 means every solution line in the file replayed to its required target. The output is pasted verbatim. These are local checks only and they register nothing on SAIR.

The submission rule is at most 500 solution lines per file, so the table is split into parts of that size. Parts are ordered so that the ids most likely to be the unique shortest come first: proved-optimal ids first, then increasing path length.

## `submission/ac/part-01.txt`

Solution lines: 500. Bytes: 134725. sha256: `a425812be15a0cf603d99387418d5c53a3e280a9e1c3ab24efeb033f09105a59`. Exit code: 0.

```json
{
  "accepted": true,
  "results": [
    {
      "certificate_hash": "sha256:75dfe1849a6e23329d4ba00107b800c37f01b02db861667b12bac57c4d109767",
      "challenge_id": "ac-01635",
      "length": 8,
      "ok": true,
      "work": 62
    },
    {
      "certificate_hash": "sha256:f6b1e9cd8eb7b3778eefce5fc75c4cd8f6297dff5b4d96aaa2ebd0fbdf03ccd1",
      "challenge_id": "ac-08491",
      "length": 8,
      "ok": true,
      "work": 48
    },
    {
      "certificate_hash": "sha256:17193cdd1bae1657300d66ff33fee010bd7ce698185a69cfae8b774586d5675b",
      "challenge_id": "ac-00742",
      "length": 10,
      "ok": true,
      "work": 93
    },
    {
      "certificate_hash": "sha256:d4788321b7d030eecba2892daf2328522a93ba6f1b6ced9022c09fbc0cc49263",
      "challenge_id": "ac-01411",
      "length": 11,
      "ok": true,
      "work": 126
    },
    {
      "certificate_hash": "sha256:09cb7b6558ffc60dff8c055134bcbdf9e418854dcc0c9ebc90f224ddf8f8573f",
      "challenge_id": "ac-04631",
      "length": 11,
      "ok": true,
      "work": 114
    },
    {
      "certificate_hash": "sha256:87c5fd3cd065de5303d5fc83951238bc9147edc49a8bff18a3f8ccb17ad164b7",
      "challenge_id": "ac-01586",
      "length": 13,
      "ok": true,
      "work": 159
    },
    {
      "certificate_hash": "sha256:c3e7521864f8ed43aa615c970d6f6b08a1a3602eeaba51bb34502eb187a238bc",
      "challenge_id": "ac-03493",
      "length": 13,
      "ok": true,
      "work": 178
    },
    {
      "certificate_hash": "sha256:2911da17e6a5ed759f6f49f4abf32e38978c93479e7954335a63f2fdefb2810e",
      "challenge_id": "ac-03501",
      "length": 13,
      "ok": true,
      "work": 164
    },
    {
      "certificate_hash": "sha256:0c46998d588dc43e4f46a9b895bf68fa80f2c3d4d9e4dae745ccc04783827a6a",
      "challenge_id": "ac-04705",
      "length": 13,
      "ok": true,
      "work": 203
    },
    {
      "certificate_hash": "sha256:184269ce7925ed78a089053cd94d6b894b80c3cb6d206831f7b39f1dc2267a80",
      "challenge_id": "ac-07445",
      "length": 13,
      "ok": true,
      "work": 129
    },
    {
      "certificate_hash": "sha256:dd3e9d0dfa9b0c8adaa11ddb32de3ef3bdd326e096c21ddba2cb2788845583dc",
      "challenge_id": "ac-00488",
      "length": 14,
      "ok": true,
      "work": 152
    },
    {
      "certificate_hash": "sha256:a1bce4f76dac7851d8c9c8593dc361e61a98f9e8c2c5ae498a071b189d891f56",
      "challenge_id": "ac-00807",
      "length": 14,
      "ok": true,
      "work": 180
    },
    {
      "certificate_hash": "sha256:39b77330a193ef199027d226b9fb845809d8b5178ee5e9cf134f11fc83d7071a",
      "challenge_id": "ac-00894",
      "length": 14,
      "ok": true,
      "work": 196
    },
    {
      "certificate_hash": "sha256:4cbe5ef761bed6ed68461f0f228c9e43f1bf59ba5c935299d229b0b563e9f9e9",
      "challenge_id": "ac-01751",
      "length": 14,
      "ok": true,
      "work": 168
    },
    {
      "certificate_hash": "sha256:5e4cb5bc0319a0062247b15e2d0c117999fa83ccbc3b6fc745e1c384b343dd12",
      "challenge_id": "ac-01795",
      "length": 14,
      "ok": true,
      "work": 180
    },
    {
      "certificate_hash": "sha256:ac8e81afa47d8c1a629f0a6a2da95f8634e698bf47f0e03b87c6a9a8617e0fd0",
      "challenge_id": "ac-01808",
      "length": 14,
      "ok": true,
      "work": 173
    },
    {
      "certificate_hash": "sha256:ec8f67712174bf7ef2b13c9589bc33c9f0dd6ca8b0932f4f5b674f7e62a9b478",
      "challenge_id": "ac-02008",
      "length": 14,
      "ok": true,
      "work": 200
    },
    {
      "certificate_hash": "sha256:f2894937b2932d573bcfa773e201fbd319b0d117654f0ecc65708c828eda617a",
      "challenge_id": "ac-02067",
      "length": 14,
      "ok": true,
      "work": 162
    },
    {
      "certificate_hash": "sha256:aa8c1b042e93c999c5b953a3ed4056c5579ac22e68da84c5ce36e6627ef5af3c",
      "challenge_id": "ac-02761",
      "length": 14,
      "ok": true,
      "work": 190
    },
    {
      "certificate_hash": "sha256:f1084d90f36139bebb787649307776f5d6185b509a4d3cc0b948b14cb553fb36",
      "challenge_id": "ac-03812",
      "length": 14,
      "ok": true,
      "work": 189
    },
    {
      "certificate_hash": "sha256:3e457a5d5b8e809b9f15050d4e37a6e115a3685ad658fdd275af92c55b37d5e2",
      "challenge_id": "ac-04246",
      "length": 14,
      "ok": true,
      "work": 163
    },
    {
      "certificate_hash": "sha256:604115ee9992a1a81d5a9c7a3220059add44109456b317d6de2137b259ef60b8",
      "challenge_id": "ac-05765",
      "length": 14,
      "ok": true,
      "work": 216
    },
    {
      "certificate_hash": "sha256:01355e5010112c6796ea92460d9accdefbf5b9dc9200e727fc03846653eaa58c",
      "challenge_id": "ac-06467",
      "length": 14,
      "ok": true,
      "work": 169
    },
    {
      "certificate_hash": "sha256:54d87f4161ec6e4a4945e37dc67284f3bd431f98c7de0f7fc8e7d1d2ba5cc763",
      "challenge_id": "ac-06507",
      "length": 14,
      "ok": true,
      "work": 199
    },
    {
      "certificate_hash": "sha256:7bfe462cd4b7a90a6384d0c3d84695e0855d12c89458ba4144d1ce5d22eafd76",
      "challenge_id": "ac-06530",
      "length": 14,
      "ok": true,
      "work": 207
    },
    {
      "certificate_hash": "sha256:38174cb5ff066114cc294e7767d9d7b52d5d77c7b5f4440b0d06658b22e8a64e",
      "challenge_id": "ac-07248",
      "length": 14,
      "ok": true,
      "work": 189
    },
    {
      "certificate_hash": "sha256:e7e806b4e322097e01adb23db2c8e975ed53aacb24efbdcae38da0aad944734c",
      "challenge_id": "ac-07280",
      "length": 14,
      "ok": true,
      "work": 170
    },
    {
      "certificate_hash": "sha256:b3f0388cdc9bbf5715a388a464643404ed65c6e7c6bb31e3e7e0f64471e6d5e4",
      "challenge_id": "ac-08374",
      "length": 14,
      "ok": true,
      "work": 179
    },
    {
      "certificate_hash": "sha256:9067afe80a50e141644f186638b6f5ea05b5ffc24aa8fd3118195f11cc0108b6",
      "challenge_id": "ac-08408",
      "length": 14,
      "ok": true,
      "work": 205
    },
    {
      "certificate_hash": "sha256:3590d7e68aac9d6607a88a4809bcbff201dc262b341307468e70b2ed1ee6d65f",
      "challenge_id": "ac-09434",
      "length": 14,
      "ok": true,
      "work": 166
    },
    {
      "certificate_hash": "sha256:46cd76a8a11c96fe9a8cd22c3a2283258ac157d1a60b9750708c1513e6a629d8",
      "challenge_id": "ac-09621",
      "length": 14,
      "ok": true,
      "work": 174
    },
    {
      "certificate_hash": "sha256:a0d8cffb3eb0d902b9acace8fbee543f3e980fa999e68309f500b40680c5427f",
      "challenge_id": "ac-09846",
      "length": 14,
      "ok": true,
      "work": 188
    },
    {
      "certificate_hash": "sha256:013822c0c03f3cd45115f1b6f9a56f7999db2bb0c38be1da4c45eefaac043964",
      "challenge_id": "ac-00236",
      "length": 15,
      "ok": true,
      "work": 193
    },
    {
      "certificate_hash": "sha256:173533d903aea123812f4d4adf3d7e784c97ca2efcee8ddf55010d072aceb1fd",
      "challenge_id": "ac-00343",
      "length": 15,
      "ok": true,
      "work": 212
    },
    {
      "certificate_hash": "sha256:f5a59e71c9121eae89c3be6c94bb054e943844b3a1e6f4f99e54a5a9cee5f874",
      "challenge_id": "ac-02744",
      "length": 15,
      "ok": true,
      "work": 216
    },
    {
      "certificate_hash": "sha256:8f7528d6f4d163eb1067326008b0e96ba514a8382a02788e75af3278c1b6e43f",
      "challenge_id": "ac-03578",
      "length": 15,
      "ok": true,
      "work": 195
    },
    {
      "certificate_hash": "sha256:c4be887a7b2b8a261019d8bc6f3f4781a2eb6b5a6112316d3e324a973225229b",
      "challenge_id": "ac-03953",
      "length": 15,
      "ok": true,
      "work": 234
    },
    {
      "certificate_hash": "sha256:e1ec5ef6d6c3e21df88d2b56972a15eafd56f2267fc7e4020377213c3277e6b4",
      "challenge_id": "ac-04136",
      "length": 15,
      "ok": true,
      "work": 214
    },
    {
      "certificate_hash": "sha256:dee773ed2c754802cc129fcd02a9ad73e7e69e4a440bfdb9c40331fa8d461d4e",
      "challenge_id": "ac-04662",
      "length": 15,
      "ok": true,
      "work": 198
    },
    {
      "certificate_hash": "sha256:dcb25af96fe83fe53763a031d89274380176a0bee4d84cb1ddaf306cf7e2516c",
      "challenge_id": "ac-05288",
      "length": 15,
      "ok": true,
      "work": 206
    },
    {
      "certificate_hash": "sha256:4ffc8705384a0d8c86a8e0a6a853d7eedc8648bfad8007e1998d54e3b605c34e",
      "challenge_id": "ac-05532",
      "length": 15,
      "ok": true,
      "work": 190
    },
    {
      "certificate_hash": "sha256:0671d04adc433d3f8755e2453c3d6de3f6b0e1de33ffda07c968a670de274c1a",
      "challenge_id": "ac-06154",
      "length": 15,
      "ok": true,
      "work": 200
    },
    {
      "certificate_hash": "sha256:30c827ca98dded39f3baf8b784e1d180edb0c414d66517b3a0ab3b6b0f2bbe14",
      "challenge_id": "ac-06232",
      "length": 15,
      "ok": true,
      "work": 216
    },
    {
      "certificate_hash": "sha256:4b7c02cdfea8421cea7c44f1d5ae7163e5cedab53653f511b0c249010d69bf2f",
      "challenge_id": "ac-06305",
      "length": 15,
      "ok": true,
      "work": 201
    },
    {
      "certificate_hash": "sha256:51149d1d0da93013a973c1b57b4ee2b8f4677c18e6c0477682f203e02ae4d609",
      "challenge_id": "ac-06318",
      "length": 15,
      "ok": true,
      "work": 174
    },
    {
      "certificate_hash": "sha256:bcc9f0f6d350b2b60bf7b1e5ddb059f78bae796bdc451882bac87771dd0ba776",
      "challenge_id": "ac-06500",
      "length": 15,
      "ok": true,
      "work": 163
    },
    {
      "certificate_hash": "sha256:2c1731dfc59dca14cc0342bda03c0055b8733dcf53416a9f33a9f5d3deced562",
      "challenge_id": "ac-07565",
      "length": 15,
      "ok": true,
      "work": 207
    },
    {
      "certificate_hash": "sha256:18a85a7403f8d9412397b8ef3378dffbacff0a791d17deec24ff5c4a60236450",
      "challenge_id": "ac-08495",
      "length": 15,
      "ok": true,
      "work": 188
    },
    {
      "certificate_hash": "sha256:84539f3b7adec544b8f18cc85ed1da955bdef66f36a4fee51e6150b1114301e7",
      "challenge_id": "ac-08671",
      "length": 15,
      "ok": true,
      "work": 187
    },
    {
      "certificate_hash": "sha256:53777f1ace96c5e9c6388cdb73727faf44b6ae99df17e95138a7be88433d19f1",
      "challenge_id": "ac-09951",
      "length": 15,
      "ok": true,
      "work": 191
    },
    {
      "certificate_hash": "sha256:efd83e8eefd622470044754fc787f81a1b25fc41b4fa4e82f77018262180805c",
      "challenge_id": "ac-01143",
      "length": 16,
      "ok": true,
      "work": 230
    },
    {
      "certificate_hash": "sha256:9d0b12024aaac15546a321a83cd4d390c72d4335804c1d3559d81a4020fdaf5e",
      "challenge_id": "ac-02634",
      "length": 16,
      "ok": true,
      "work": 220
    },
    {
      "certificate_hash": "sha256:1162cec8ab83ec57f4ee379089d134d6fb3dc4ae4a0cefd6790045bf570fcfcc",
      "challenge_id": "ac-03108",
      "length": 16,
      "ok": true,
      "work": 215
    },
    {
      "certificate_hash": "sha256:d2f42b3437992276045e2e631e9d2006140b1fe0c783000e29f734d820f557a1",
      "challenge_id": "ac-03448",
      "length": 16,
      "ok": true,
      "work": 229
    },
    {
      "certificate_hash": "sha256:ee9d382b920dc4fba3796fbfa19838b2cf7572833bb16a05cf677f4f46e442cc",
      "challenge_id": "ac-03756",
      "length": 16,
      "ok": true,
      "work": 214
    },
    {
      "certificate_hash": "sha256:6d5372bcb31caf8567f3cc5623ff052df4cd02b280e7c46ae963b04923253479",
      "challenge_id": "ac-03928",
      "length": 16,
      "ok": true,
      "work": 218
    },
    {
      "certificate_hash": "sha256:581f658b189794a7f832072abed6284c6448e7ab5b11bd426f6481bf46c81c2b",
      "challenge_id": "ac-03932",
      "length": 16,
      "ok": true,
      "work": 230
    },
    {
      "certificate_hash": "sha256:c95c067de32b7d45d37a66669c2c2716c4fbb0c6ec7aee53489f5fa9d5ace20e",
      "challenge_id": "ac-04272",
      "length": 16,
      "ok": true,
      "work": 245
    },
    {
      "certificate_hash": "sha256:02747a03f0ca9b9dfbad6e3602ec364b2019c046df38f05eaf6aca61647d7d4f",
      "challenge_id": "ac-04337",
      "length": 16,
      "ok": true,
      "work": 218
    },
    {
      "certificate_hash": "sha256:ea15cf7d9f0f396541fb5699a1c855dfe9a9a7acfb6a33598b6b018f50a07028",
      "challenge_id": "ac-05258",
      "length": 16,
      "ok": true,
      "work": 252
    },
    {
      "certificate_hash": "sha256:93e89dc0137faa499127247550df7f8d743a9386868313a8e348046958b76685",
      "challenge_id": "ac-05305",
      "length": 16,
      "ok": true,
      "work": 213
    },
    {
      "certificate_hash": "sha256:9b01555642d1ef70da6bf7e71c2056d9f6c35141204d92bc543e71c5dfb1b36d",
      "challenge_id": "ac-05320",
      "length": 16,
      "ok": true,
      "work": 220
    },
    {
      "certificate_hash": "sha256:77c2c67205eaf6a722a77eec52ae69f80ba6216198c7b4bb13ba0ee1137e3f42",
      "challenge_id": "ac-05625",
      "length": 16,
      "ok": true,
      "work": 217
    },
    {
      "certificate_hash": "sha256:e1a8f86e21e97b54c77978d5f3411f30ee50ac7ec2dd025bc3e3280d618ee853",
      "challenge_id": "ac-06244",
      "length": 16,
      "ok": true,
      "work": 229
    },
    {
      "certificate_hash": "sha256:8bc994fb62c73de1ea0dad3a0a99b925c38574bf86de38cd8e3a2485f0abcc45",
      "challenge_id": "ac-06821",
      "length": 16,
      "ok": true,
      "work": 222
    },
    {
      "certificate_hash": "sha256:d7f8ac711f27f5ed3a18b826ae1771562a81754ea0f5e806db926a2e56510b71",
      "challenge_id": "ac-07106",
      "length": 16,
      "ok": true,
      "work": 233
    },
    {
      "certificate_hash": "sha256:2ac991d73c2ce4dd3c552124ca353f3f7e45ec3d7f063287fc5184f565d73f8f",
      "challenge_id": "ac-09292",
      "length": 16,
      "ok": true,
      "work": 235
    },
    {
      "certificate_hash": "sha256:95c5ddad46137f4ea2aaf01dd6cf88dd58a6e66d89fe86490b2f1e825c215e57",
      "challenge_id": "ac-00977",
      "length": 17,
      "ok": true,
      "work": 224
    },
    {
      "certificate_hash": "sha256:8f062bdba06b784392546387a4b27c68277fd32c6d148f5aebaf20ed9e688edb",
      "challenge_id": "ac-08580",
      "length": 17,
      "ok": true,
      "work": 252
    },
    {
      "certificate_hash": "sha256:3d6df5191ba66d7b08d8fe925ac291d4acbc76f22582d1e3195aa412e54e9819",
      "challenge_id": "ac-09594",
      "length": 17,
      "ok": true,
      "work": 187
    },
    {
      "certificate_hash": "sha256:5d03b5dcfb8bc6e8c225efcc4110c59e2658f8bb8cedd29c9f5063f30bc62ef2",
      "challenge_id": "ac-00705",
      "length": 18,
      "ok": true,
      "work": 289
    },
    {
      "certificate_hash": "sha256:4cb7f4d5ae06f94907ef7d9407c0f70d8d04f914e8fb2da5f039eeefc9075b6f",
      "challenge_id": "ac-03855",
      "length": 18,
      "ok": true,
      "work": 256
    },
    {
      "certificate_hash": "sha256:f78f8fc873b2934a316e76148a3290412f54d4fdb04c92196ea9654d3efc128a",
      "challenge_id": "ac-04359",
      "length": 18,
      "ok": true,
      "work": 175
    },
    {
      "certificate_hash": "sha256:32cc5b5b131c712b73eb1016b875ffd89d251cc5f4bdd52c727607361c479360",
      "challenge_id": "ac-05896",
      "length": 18,
      "ok": true,
      "work": 266
    },
    {
      "certificate_hash": "sha256:9641f659bff2bb80f3e1eb21109da4dccca97707dd0e57e9387d85106efb87b5",
      "challenge_id": "ac-06645",
      "length": 18,
      "ok": true,
      "work": 310
    },
    {
      "certificate_hash": "sha256:79d44de9d26d23169fd620cc68f9fc5433289ed792bafa46d4b2194ca2e6a6fd",
      "challenge_id": "ac-10029",
      "length": 18,
      "ok": true,
      "work": 251
    },
    {
      "certificate_hash": "sha256:8729e776995b59408c2c0b54b8894c4f2ac1ee254c952b27922a2195c1cbaf7b",
      "challenge_id": "ac-06225",
      "length": 19,
      "ok": true,
      "work": 221
    },
    {
      "certificate_hash": "sha256:f7841288c016f5893a34a009f9d596cd769704f168b5b785f3f48d7baa4fec89",
      "challenge_id": "ac-03576",
      "length": 20,
      "ok": true,
      "work": 287
    },
    {
      "certificate_hash": "sha256:4dadac73029e39c2429d8e722ef6f88699b422e4570b6236e194ed523a4e2efa",
      "challenge_id": "ac-08327",
      "length": 20,
      "ok": true,
      "work": 223
    },
    {
      "certificate_hash": "sha256:f3fffc167713d6d6c6889b98a01b16ebf0bfa14ce7c010d8c81de3a7fd43afd1",
      "challenge_id": "ac-09058",
      "length": 20,
      "ok": true,
      "work": 305
    },
    {
      "certificate_hash": "sha256:4ef1c6e9c8bf68a34bace84bca559055f8f3b3ef44b5b4ab8363091bf6402bed",
      "challenge_id": "ac-07723",
      "length": 21,
      "ok": true,
      "work": 318
    },
    {
      "certificate_hash": "sha256:2c4947c3de916c3fb29d1366a4637f3d50e848be8c016f0a7b6daff607bfb754",
      "challenge_id": "ac-00337",
      "length": 22,
      "ok": true,
      "work": 353
    },
    {
      "certificate_hash": "sha256:693c0e21966788687558b73b0ce7ecd7e33c7fff9d3dd6c446dfcb2c3fc263e8",
      "challenge_id": "ac-07852",
      "length": 23,
      "ok": true,
      "work": 311
    },
    {
      "certificate_hash": "sha256:1af3d7b34300c4d4d94b2726d529dcc1a9c3e4a41af184d0ca34f03e8f219f5f",
      "challenge_id": "ac-10115",
      "length": 23,
      "ok": true,
      "work": 287
    },
    {
      "certificate_hash": "sha256:2758b76613efde187f3cc672bb6343be32c121ff0c46f083ff6c77c23b32a862",
      "challenge_id": "ac-02989",
      "length": 24,
      "ok": true,
      "work": 370
    },
    {
      "certificate_hash": "sha256:f0da9b048edc660a69509d46e471cfa7f0d62d2aa0cba98590c54134a9f6835e",
      "challenge_id": "ac-05668",
      "length": 24,
      "ok": true,
      "work": 375
    },
    {
      "certificate_hash": "sha256:190244f9fca015b962813bd7a9a075740a4ce28b8d1a76c5e5966ce937f09c51",
      "challenge_id": "ac-05091",
      "length": 25,
      "ok": true,
      "work": 481
    },
    {
      "certificate_hash": "sha256:b5ffdba8c961adb715a50ab4469c392f6073448c057d199a4f6ae6cf24d28b3a",
      "challenge_id": "ac-02661",
      "length": 27,
      "ok": true,
      "work": 407
    },
    {
      "certificate_hash": "sha256:e1a2893a9f6410dd091467b168fce3b09e0dce0015f3024d6aa47bf8a19673bf",
      "challenge_id": "ac-08587",
      "length": 27,
      "ok": true,
      "work": 375
    },
    {
      "certificate_hash": "sha256:dd4650792e4a8a4973ac1b228e47f199c916fb6ab8a576e9d334c60d05629f17",
      "challenge_id": "ac-08702",
      "length": 27,
      "ok": true,
      "work": 383
    },
    {
      "certificate_hash": "sha256:6ac72270da6deaca85055c2fc337eb0977f7a09d9e1f5d6d11b8ad7e08d94d09",
      "challenge_id": "ac-08449",
      "length": 29,
      "ok": true,
      "work": 425
    },
    {
      "certificate_hash": "sha256:28c510993b9da61721891889e1e81dce60c874527617a2dcab54d8067c97f69c",
      "challenge_id": "ac-03945",
      "length": 30,
      "ok": true,
      "work": 447
    },
    {
      "certificate_hash": "sha256:cdf318d35419686e88f6f76abe2a143001337d6f30bc983937a611e39d7fe5c7",
      "challenge_id": "ac-00484",
      "length": 32,
      "ok": true,
      "work": 451
    },
    {
      "certificate_hash": "sha256:79f5b942b91d55b25a382e733e087a05d82a0e341e01b528b0f7c9a074c0bf6a",
      "challenge_id": "ac-03644",
      "length": 33,
      "ok": true,
      "work": 543
    },
    {
      "certificate_hash": "sha256:5ed14e739a2e36db478e44e725f8ec4089967b9e71c9dc45ffa3cbb0610c4561",
      "challenge_id": "ac-07673",
      "length": 33,
      "ok": true,
      "work": 554
    },
    {
      "certificate_hash": "sha256:a839bb370f1e7bf42ff447760924bd44082d46257d533e8fe7c4271faeb8fef1",
      "challenge_id": "ac-07084",
      "length": 34,
      "ok": true,
      "work": 540
    },
    {
      "certificate_hash": "sha256:c949ffbb4c2afa58840e14e48ff1df19a1e245d702375420419a3e97f9113dab",
      "challenge_id": "ac-01561",
      "length": 36,
      "ok": true,
      "work": 644
    },
    {
      "certificate_hash": "sha256:b890439b87b205c5db350bd9a227c227d8a03aeaface857343dbd8c31084aee4",
      "challenge_id": "ac-05558",
      "length": 37,
      "ok": true,
      "work": 545
    },
    {
      "certificate_hash": "sha256:617730c1cd0cda11a6afb4d5267defd3f57eb9363e888c65c2839b6275124151",
      "challenge_id": "ac-04278",
      "length": 38,
      "ok": true,
      "work": 490
    },
    {
      "certificate_hash": "sha256:a8486ecb6aa789a7032c154953d14521039388b967fe656263e8cf57bf339be6",
      "challenge_id": "ac-08263",
      "length": 39,
      "ok": true,
      "work": 500
    },
    {
      "certificate_hash": "sha256:dcf6d42612915508a23458ece344ab8d54959ec0b27a721f1d020c9fcb1d31f8",
      "challenge_id": "ac-07163",
      "length": 40,
      "ok": true,
      "work": 609
    },
    {
      "certificate_hash": "sha256:12dd17661f1f6c298495a6eaf8d30bfeadd9d6ea96b39246c9a2cb4ef52c2afc",
      "challenge_id": "ac-05703",
      "length": 41,
      "ok": true,
      "work": 530
    },
    {
      "certificate_hash": "sha256:8533b4c76e2b61f0d6d821d840a8a3b43a1c5402460aed84459f6ef53c04e84a",
      "challenge_id": "ac-01217",
      "length": 42,
      "ok": true,
      "work": 507
    },
    {
      "certificate_hash": "sha256:153c24a50a99378b9743a5f2018c6f084b661bf75741e9f7c00fb823bc58a59f",
      "challenge_id": "ac-01685",
      "length": 42,
      "ok": true,
      "work": 651
    },
    {
      "certificate_hash": "sha256:0f209b3466fb3c59f1822c82f291ba1c78f437d39ac305ef02f9f592eac77807",
      "challenge_id": "ac-00104",
      "length": 43,
      "ok": true,
      "work": 516
    },
    {
      "certificate_hash": "sha256:0ac3d1dc8e376031b5f9199f41c5c6d9268184999ef4041e06ff88d6887f615b",
      "challenge_id": "ac-08920",
      "length": 43,
      "ok": true,
      "work": 771
    },
    {
      "certificate_hash": "sha256:ce15bd38bb701501feca926826ca83459499e1bffd3cb733c90fb49dbeb88f82",
      "challenge_id": "ac-06960",
      "length": 45,
      "ok": true,
      "work": 555
    },
    {
      "certificate_hash": "sha256:e76a1677ff73d844df1890e6a4b5a327d7ee72284e7788244cb768bf687ac936",
      "challenge_id": "ac-04999",
      "length": 47,
      "ok": true,
      "work": 619
    },
    {
      "certificate_hash": "sha256:92f39bd573e67862086c4c4dc5c9f1f72ff0a81904cdd1031f7f402d76f5e7a2",
      "challenge_id": "ac-06639",
      "length": 47,
      "ok": true,
      "work": 710
    },
    {
      "certificate_hash": "sha256:672c82141cb7445c9c3058864e459d5e03033ed44be3feebd4c86c1099ade344",
      "challenge_id": "ac-00201",
      "length": 48,
      "ok": true,
      "work": 704
    },
    {
      "certificate_hash": "sha256:3352a4e445a7af2f4e52f81670cf600d1a0d7425f2685c2e221d8eef81b21f39",
      "challenge_id": "ac-05262",
      "length": 48,
      "ok": true,
      "work": 731
    },
    {
      "certificate_hash": "sha256:798303c071cb85dee2e4fd761bdabab89fc896101d74b2ba0d47813c160eba4e",
      "challenge_id": "ac-05578",
      "length": 49,
      "ok": true,
      "work": 704
    },
    {
      "certificate_hash": "sha256:fed2f38635d9d7c8927972a57ce172d8aec21b35f2c7a7478e77ec3b606d32b7",
      "challenge_id": "ac-05393",
      "length": 50,
      "ok": true,
      "work": 715
    },
    {
      "certificate_hash": "sha256:03264d97942410e8b51db28a8a2967f6c8e7851399ad0bbb276b458233b6d3ad",
      "challenge_id": "ac-05653",
      "length": 50,
      "ok": true,
      "work": 670
    },
    {
      "certificate_hash": "sha256:2eccdb5fa476697f15c559c7a8cae8789bb2799a7992c98932c5a2ca448a0d81",
      "challenge_id": "ac-00150",
      "length": 54,
      "ok": true,
      "work": 869
    },
    {
      "certificate_hash": "sha256:6363e66d61d31cd8d3d5f3b9f737641e9970e29b758bcb921b6171a09a6aa750",
      "challenge_id": "ac-04316",
      "length": 54,
      "ok": true,
      "work": 840
    },
    {
      "certificate_hash": "sha256:528dfc1f743bf2d35a13126368a3ab7a1e23e4589cd6ea046f3edcdc07990a33",
      "challenge_id": "ac-08646",
      "length": 55,
      "ok": true,
      "work": 763
    },
    {
      "certificate_hash": "sha256:e3e0cf934eca1426868959110cc8f99bdb6ac31fcf233cbfb8a715336e6936fa",
      "challenge_id": "ac-09230",
      "length": 56,
      "ok": true,
      "work": 1047
    },
    {
      "certificate_hash": "sha256:28d13932a5a514210b4eef8b96f8c78b28705ce8e579ec5b0fb74e1cc8ea037a",
      "challenge_id": "ac-09839",
      "length": 57,
      "ok": true,
      "work": 869
    },
    {
      "certificate_hash": "sha256:cb02269dceb4758fa3f36d53c5ffdf185ef792bbf4a02c42e941c2cc91894f11",
      "challenge_id": "ac-09868",
      "length": 57,
      "ok": true,
      "work": 755
    },
    {
      "certificate_hash": "sha256:46ad2a954bf87bce43e77c9eef5ef8ac7586884e3690ea34bd2d8674aafdfe93",
      "challenge_id": "ac-06124",
      "length": 59,
      "ok": true,
      "work": 1096
    },
    {
      "certificate_hash": "sha256:8ec5ac43ed7309ec17de644feb747d3b4ee9fcd479f950d14558e12ae21a58d7",
      "challenge_id": "ac-06898",
      "length": 59,
      "ok": true,
      "work": 891
    },
    {
      "certificate_hash": "sha256:bacb1c13bc5578a2f26691a8fefff1815d801a25f0a9169c7428942b57b6a13c",
      "challenge_id": "ac-04739",
      "length": 60,
      "ok": true,
      "work": 1065
    },
    {
      "certificate_hash": "sha256:d224b73e12db46b7ddb503bb82eacaca715a82da2c7772540d7c8fdeb0474057",
      "challenge_id": "ac-09870",
      "length": 60,
      "ok": true,
      "work": 1105
    },
    {
      "certificate_hash": "sha256:0a63a6ed6faa63b0ba2f316c54369af552e518cb0057fb3d768970df44f71874",
      "challenge_id": "ac-07004",
      "length": 62,
      "ok": true,
      "work": 879
    },
    {
      "certificate_hash": "sha256:fa59c203849a739b2a04c382adee1ece394a4f9c248fec5e0212c6dea5dbf8c2",
      "challenge_id": "ac-04157",
      "length": 63,
      "ok": true,
      "work": 1025
    },
    {
      "certificate_hash": "sha256:821adb8332dd72c0392cefc251449669beeb075a33c854f35d23cd95464e5fe0",
      "challenge_id": "ac-02061",
      "length": 65,
      "ok": true,
      "work": 1239
    },
    {
      "certificate_hash": "sha256:bf039177d9df91b489c9d470fe617b7b56bcd6abbe185068b8ff15b66280821f",
      "challenge_id": "ac-05418",
      "length": 65,
      "ok": true,
      "work": 1016
    },
    {
      "certificate_hash": "sha256:88812ef8d26b21d6b1d7b8625dfe609fae91a4cbf8d3755a68a22070e25cd9b6",
      "challenge_id": "ac-00541",
      "length": 66,
      "ok": true,
      "work": 1348
    },
    {
      "certificate_hash": "sha256:1ee10b72322f1dd25919fc74f3df99e730125717d9b09fe68aac4abaa57cee51",
      "challenge_id": "ac-01759",
      "length": 66,
      "ok": true,
      "work": 989
    },
    {
      "certificate_hash": "sha256:019a181a17b0a270211e9d9e9b91a2f90f44466edf42e7d97f20ec180a73dadb",
      "challenge_id": "ac-03679",
      "length": 67,
      "ok": true,
      "work": 1002
    },
    {
      "certificate_hash": "sha256:e39649d62aef9ddc42c3e1c03cc00899e5f677e06d89dd9d82b864d2692a7f83",
      "challenge_id": "ac-00678",
      "length": 68,
      "ok": true,
      "work": 1079
    },
    {
      "certificate_hash": "sha256:db968c84483ba8de3bdd458ecf92b009890d29379017274aabd24b0568a3b6f5",
      "challenge_id": "ac-01708",
      "length": 68,
      "ok": true,
      "work": 1155
    },
    {
      "certificate_hash": "sha256:54d15403ffd3b0b70c8c7addf89b01e3960c123e23435ee5a1bcbf4e1b373c80",
      "challenge_id": "ac-07434",
      "length": 70,
      "ok": true,
      "work": 1329
    },
    {
      "certificate_hash": "sha256:2d97993a64325f72396ee2f3a6c6d1808cb16c6529a17795e79df8a1db53e234",
      "challenge_id": "ac-01198",
      "length": 71,
      "ok": true,
      "work": 977
    },
    {
      "certificate_hash": "sha256:35bba3e29f0cbe4c30365ca23194802eeb73e0faa591a7e338781512c9c3b456",
      "challenge_id": "ac-09267",
      "length": 71,
      "ok": true,
      "work": 1228
    },
    {
      "certificate_hash": "sha256:5a61ed60459d32c878b522fc3768949e237e375c1cd60d75a69ed0265ab25066",
      "challenge_id": "ac-08252",
      "length": 72,
      "ok": true,
      "work": 1029
    },
    {
      "certificate_hash": "sha256:272f6f85414c2f2d84a874de18bdc22909aa93ec0efca430f67dba7b3de9df9d",
      "challenge_id": "ac-09776",
      "length": 72,
      "ok": true,
      "work": 983
    },
    {
      "certificate_hash": "sha256:9116d3c4cb7a5dc1efc8f7abec8824b1670e8c7ac1e355fab44c387ac5795930",
      "challenge_id": "ac-04211",
      "length": 73,
      "ok": true,
      "work": 1062
    },
    {
      "certificate_hash": "sha256:9d044a488681352f74be207a6110734370abbd4025d82b6658210361de3854db",
      "challenge_id": "ac-09964",
      "length": 76,
      "ok": true,
      "work": 1192
    },
    {
      "certificate_hash": "sha256:b40ba5cf39f95e93bc7c3c62ed969887852dae130a475fad116139d7f3f34d86",
      "challenge_id": "ac-08469",
      "length": 77,
      "ok": true,
      "work": 1187
    },
    {
      "certificate_hash": "sha256:fd5fc8c1ec277357cbb329cb0cff3e64ca44afcc9878ecd25f584a3f11022ec2",
      "challenge_id": "ac-05702",
      "length": 79,
      "ok": true,
      "work": 1294
    },
    {
      "certificate_hash": "sha256:a8fae9d4b7bccdbf4666fd3778182db093e9cc472f048137f2b116e4e5e4005b",
      "challenge_id": "ac-08394",
      "length": 79,
      "ok": true,
      "work": 1151
    },
    {
      "certificate_hash": "sha256:717b8205c20c11f5ed3ef3c1b395f3771a4a9ca4c15f23f274a29a99c3b18013",
      "challenge_id": "ac-08649",
      "length": 80,
      "ok": true,
      "work": 1089
    },
    {
      "certificate_hash": "sha256:b30b56af30e77963b85f1ed2cb5114b423b08837f89219418b8ebebe0d9d40ee",
      "challenge_id": "ac-01089",
      "length": 81,
      "ok": true,
      "work": 1518
    },
    {
      "certificate_hash": "sha256:7fd5487d1432f58e568431d6dead2e8fe55f820ce2fb77b750de1a71431d465c",
      "challenge_id": "ac-07492",
      "length": 81,
      "ok": true,
      "work": 1682
    },
    {
      "certificate_hash": "sha256:dd30487b299e3d87a4b9667afd2b8b84b800063bb77a979dfac2f2a43477a73f",
      "challenge_id": "ac-07542",
      "length": 81,
      "ok": true,
      "work": 1145
    },
    {
      "certificate_hash": "sha256:9ce0ee9efc77527f7383f8a71c4899287658e86d69b3f041782a4e45301b10bc",
      "challenge_id": "ac-09825",
      "length": 81,
      "ok": true,
      "work": 1084
    },
    {
      "certificate_hash": "sha256:fac3d0a4b1381579260d5f33a4740570f4e444bbbe175697c1e6d3927959b01d",
      "challenge_id": "ac-05343",
      "length": 82,
      "ok": true,
      "work": 1230
    },
    {
      "certificate_hash": "sha256:e03af3254e0ec30ec0526539d1961d0509cb2cabe0d84fa39c1f59092e7ea3c8",
      "challenge_id": "ac-05064",
      "length": 84,
      "ok": true,
      "work": 1179
    },
    {
      "certificate_hash": "sha256:c492e8d3db487d352448ab18890e16035a37a7ac85f3a77ddafa5c52fc832f11",
      "challenge_id": "ac-05659",
      "length": 85,
      "ok": true,
      "work": 1340
    },
    {
      "certificate_hash": "sha256:decf183007837426ef78b5f26ee5fa52229f1217bb84a2b7a3b1df5cdf7e8f15",
      "challenge_id": "ac-00145",
      "length": 87,
      "ok": true,
      "work": 1225
    },
    {
      "certificate_hash": "sha256:116e710689e92ce2cbc988fec2c7adb8765d36409084e4d62aafa395c3c450c3",
      "challenge_id": "ac-00171",
      "length": 88,
      "ok": true,
      "work": 1279
    },
    {
      "certificate_hash": "sha256:f73d15ccc1c3be8f63edee853687d4efc774f006317c62e514f13f804d1f3968",
      "challenge_id": "ac-00845",
      "length": 88,
      "ok": true,
      "work": 1282
    },
    {
      "certificate_hash": "sha256:53446f2d64a93bc1ddd51945afbec2ba64b1e7baf153ce2aef6e16cb9f737e60",
      "challenge_id": "ac-05911",
      "length": 88,
      "ok": true,
      "work": 1374
    },
    {
      "certificate_hash": "sha256:9e7c2b1fac7adc986013d087edf8012e1e218868da8ba016983822a7918382be",
      "challenge_id": "ac-00576",
      "length": 89,
      "ok": true,
      "work": 1265
    },
    {
      "certificate_hash": "sha256:dbc003ff3590c0ae12c524a2afd49521df583263905281e4c1149a414ea9da9b",
      "challenge_id": "ac-05410",
      "length": 89,
      "ok": true,
      "work": 1437
    },
    {
      "certificate_hash": "sha256:2b7d6eb0143779ee7b5c686e00d0db47708354ab198383ed776ef39436e2dd33",
      "challenge_id": "ac-06582",
      "length": 89,
      "ok": true,
      "work": 1315
    },
    {
      "certificate_hash": "sha256:090935b0280798110a8b6992be248d9295ea95828c5103c92b8ae0f3a680d207",
      "challenge_id": "ac-09243",
      "length": 89,
      "ok": true,
      "work": 1128
    },
    {
      "certificate_hash": "sha256:7bdbe10a5ede908975198fba0326fd225b34748651730c2c3b6bc4bea7ff755c",
      "challenge_id": "ac-06299",
      "length": 90,
      "ok": true,
      "work": 1382
    },
    {
      "certificate_hash": "sha256:27b4c0dc004b606ce81d5ac7aa23f183d9adcfb1f936941462fd7492dea703be",
      "challenge_id": "ac-05137",
      "length": 91,
      "ok": true,
      "work": 1289
    },
    {
      "certificate_hash": "sha256:aba4aba224b4ff2b17e42e81adef2f4a95a0207c71abd240a1754ab6b2d5f609",
      "challenge_id": "ac-01734",
      "length": 92,
      "ok": true,
      "work": 1301
    },
    {
      "certificate_hash": "sha256:3a4bb4a43efec198344cade905c671ca47635bd8a17120df73ed5de443593164",
      "challenge_id": "ac-04308",
      "length": 92,
      "ok": true,
      "work": 1188
    },
    {
      "certificate_hash": "sha256:e9f17cc9854eb3dcc34ac635d99660f19535fcf939615d68c77ff4dac5254e07",
      "challenge_id": "ac-07910",
      "length": 92,
      "ok": true,
      "work": 1474
    },
    {
      "certificate_hash": "sha256:795d78818b469a44856fb94c4262603aca8144f8423feebc57d2f9ef2a0d58a9",
      "challenge_id": "ac-09259",
      "length": 92,
      "ok": true,
      "work": 1392
    },
    {
      "certificate_hash": "sha256:fac6469be17f60d74d5cc36940dcc04faf624f911feb3b5e823947dbdb986519",
      "challenge_id": "ac-01113",
      "length": 93,
      "ok": true,
      "work": 1416
    },
    {
      "certificate_hash": "sha256:003b6fa126cb171a5c153451698df7374656c572637d57fb9c50ba00744f7603",
      "challenge_id": "ac-01885",
      "length": 94,
      "ok": true,
      "work": 1493
    },
    {
      "certificate_hash": "sha256:f7ec99c44ceef79e5282e943a22a6423d3c5aa6a07b9a5386386cadbf0f22e9a",
      "challenge_id": "ac-08411",
      "length": 94,
      "ok": true,
      "work": 1365
    },
    {
      "certificate_hash": "sha256:fdd3082feb3c347faeba4c4b4eeedee5458a21ec24545e92bec5ec6f2454d2ad",
      "challenge_id": "ac-02315",
      "length": 95,
      "ok": true,
      "work": 1341
    },
    {
      "certificate_hash": "sha256:1c6ef944b5bd992ff7a910d2bf4b71fb81ff6967e21404358bb382bd7798959d",
      "challenge_id": "ac-05452",
      "length": 95,
      "ok": true,
      "work": 1360
    },
    {
      "certificate_hash": "sha256:ccd86b08accb83f829f8d2cb70196362083c7ffb8561761873384baa759e2cf8",
      "challenge_id": "ac-08101",
      "length": 95,
      "ok": true,
      "work": 1554
    },
    {
      "certificate_hash": "sha256:dabb151ea4f50617bfb6d8c438c5fc050dd24ec1f4a8b58fb1aee10a0de397db",
      "challenge_id": "ac-03084",
      "length": 96,
      "ok": true,
      "work": 1369
    },
    {
      "certificate_hash": "sha256:ccf16da29abb49971060f015a631fc7498efa81bd97b45c076ad559b15e7a1b9",
      "challenge_id": "ac-05407",
      "length": 96,
      "ok": true,
      "work": 1437
    },
    {
      "certificate_hash": "sha256:970616d99ad758cae4d20c82cbd7aca436fc544e9868819fa4d862b43fe751ef",
      "challenge_id": "ac-05731",
      "length": 96,
      "ok": true,
      "work": 1490
    },
    {
      "certificate_hash": "sha256:623439dd74fa6e727e8f5e9c773024904ad61bae58c50aa8ca99707356e2df74",
      "challenge_id": "ac-00428",
      "length": 97,
      "ok": true,
      "work": 1472
    },
    {
      "certificate_hash": "sha256:e1e4211e54f9fbb7d3e401c77ac92f5cc95deff89c38a2d38532d41b62e6031d",
      "challenge_id": "ac-01359",
      "length": 97,
      "ok": true,
      "work": 1622
    },
    {
      "certificate_hash": "sha256:b2ead89bac9ddea5b5737eda663a12a2f1864e4935055fb8ef9e0134dd458fae",
      "challenge_id": "ac-01350",
      "length": 98,
      "ok": true,
      "work": 1469
    },
    {
      "certificate_hash": "sha256:13b676cbfa4e9df37ed443126c67f3314d5729929c94849dca1e3eb5e3ee7d3d",
      "challenge_id": "ac-01925",
      "length": 98,
      "ok": true,
      "work": 1407
    },
    {
      "certificate_hash": "sha256:4eef15e1c9c1bcd535948e4375f696160bd5fd7183fdba39703e5fa710a0ca42",
      "challenge_id": "ac-08806",
      "length": 98,
      "ok": true,
      "work": 1502
    },
    {
      "certificate_hash": "sha256:65e863e8eaec0ffb005ccdc8187b82a785f5d6d93eab9063589b6b399fdd54e1",
      "challenge_id": "ac-09038",
      "length": 98,
      "ok": true,
      "work": 1507
    },
    {
      "certificate_hash": "sha256:036ddf63c40068c68d46c44655f317d900480ad78ba6ee8ff6447b59d504dfda",
      "challenge_id": "ac-09734",
      "length": 98,
      "ok": true,
      "work": 1493
    },
    {
      "certificate_hash": "sha256:49d83873d9c71a1d15afd3095f1b09802f58cec9111635b2acfa79d9620e6582",
      "challenge_id": "ac-09910",
      "length": 98,
      "ok": true,
      "work": 1374
    },
    {
      "certificate_hash": "sha256:7cbe7a0736e0071b1820b53ccb0b423adc20223734df8fb7ab2c9e5d3c7b826b",
      "challenge_id": "ac-06888",
      "length": 99,
      "ok": true,
      "work": 1399
    },
    {
      "certificate_hash": "sha256:82d5dd46e633b5d3e01201eda09a3a20a108bc861a221af91b69f67ba61a476e",
      "challenge_id": "ac-01323",
      "length": 100,
      "ok": true,
      "work": 1468
    },
    {
      "certificate_hash": "sha256:bea6186c4a7e0855603aceda145051354d52bf7b8bb0689af3b45306354619c8",
      "challenge_id": "ac-01553",
      "length": 100,
      "ok": true,
      "work": 1437
    },
    {
      "certificate_hash": "sha256:de4281348dec0610222e3b5dedd673df769f81f2b04152b041a8e8934c762dc4",
      "challenge_id": "ac-02623",
      "length": 100,
      "ok": true,
      "work": 1502
    },
    {
      "certificate_hash": "sha256:a5a0425cdbb4c7b9fbecc8e213a076d6781687d942d36f40212645857aab008a",
      "challenge_id": "ac-04193",
      "length": 100,
      "ok": true,
      "work": 1407
    },
    {
      "certificate_hash": "sha256:de089f0ed76cf83ae2ef84c8f68ca4c0f1b6fc8a479bcf4a767ba79942cb5caa",
      "challenge_id": "ac-05818",
      "length": 100,
      "ok": true,
      "work": 1511
    },
    {
      "certificate_hash": "sha256:61e1169e5471dc005959c4b5f52091e69f5d3045829e8c7071823a27dd2d0d7c",
      "challenge_id": "ac-07854",
      "length": 100,
      "ok": true,
      "work": 1518
    },
    {
      "certificate_hash": "sha256:1d336ea6ec9ea9cda991fa3074f4bbb2fa52385a07bf55e15682515cc3e1be48",
      "challenge_id": "ac-08630",
      "length": 100,
      "ok": true,
      "work": 1413
    },
    {
      "certificate_hash": "sha256:8049b181f0fdf53a0da79bd786a415ec86de993b362191d5bd2674e0727345b9",
      "challenge_id": "ac-00076",
      "length": 101,
      "ok": true,
      "work": 1564
    },
    {
      "certificate_hash": "sha256:d245d255dba44e197b014801227603209f32f471e350a6747e73d926c0f23336",
      "challenge_id": "ac-00674",
      "length": 101,
      "ok": true,
      "work": 1555
    },
    {
      "certificate_hash": "sha256:3f27893109b16bc133ebdf20fc5b8d2e46ca8319a767ca87dcffac7523cc8ec4",
      "challenge_id": "ac-02665",
      "length": 101,
      "ok": true,
      "work": 1442
    },
    {
      "certificate_hash": "sha256:93a9ec65c6912990d9e5acf32fcf5b8765e0002cae3a5da9551e5b806ca16f74",
      "challenge_id": "ac-03696",
      "length": 101,
      "ok": true,
      "work": 1412
    },
    {
      "certificate_hash": "sha256:5c4a83c75b4d2c015d5df07550f9e51f114b14d40abda2ecc8be312cc445c8fa",
      "challenge_id": "ac-07667",
      "length": 101,
      "ok": true,
      "work": 1441
    },
    {
      "certificate_hash": "sha256:2d8abcd810f46784a51f54c21ae456a54242a3884e87c089121556577f42285e",
      "challenge_id": "ac-08124",
      "length": 101,
      "ok": true,
      "work": 1587
    },
    {
      "certificate_hash": "sha256:995bacb2912fd9f06c23bfbad9890a9413a97b94915958469e864ba4d346b4c6",
      "challenge_id": "ac-00163",
      "length": 102,
      "ok": true,
      "work": 1531
    },
    {
      "certificate_hash": "sha256:a9851049a23d20af58888b660dbe9d0a912010d9577bad88f1b78da297977000",
      "challenge_id": "ac-06095",
      "length": 102,
      "ok": true,
      "work": 1516
    },
    {
      "certificate_hash": "sha256:046111050321630a85dca3ff7401e56af5f7d09e9a8e47e61c0db266fe4e7261",
      "challenge_id": "ac-08923",
      "length": 102,
      "ok": true,
      "work": 1486
    },
    {
      "certificate_hash": "sha256:e2553d689524c5ef4a5e1e545e297f8cbb5aeaa62852ad5ce9b62660c4f30335",
      "challenge_id": "ac-06123",
      "length": 103,
      "ok": true,
      "work": 1666
    },
    {
      "certificate_hash": "sha256:2d1388fa33d8fe71f0d3012965b68561fa8e7481d6a3eceace45c54d156e6bf4",
      "challenge_id": "ac-01944",
      "length": 104,
      "ok": true,
      "work": 1481
    },
    {
      "certificate_hash": "sha256:7f1c1bc0759c4aaf961ba52b425e53cf9a6dfa9b5cae0596bfdc6cd3f02f6943",
      "challenge_id": "ac-03145",
      "length": 104,
      "ok": true,
      "work": 1409
    },
    {
      "certificate_hash": "sha256:9648b5c91a8e7a83c9cda40b256b4533bd4e1b06e2ea5aa96a32779bd78301f1",
      "challenge_id": "ac-05406",
      "length": 104,
      "ok": true,
      "work": 1310
    },
    {
      "certificate_hash": "sha256:440f1758ccb33b4eb364f491d12177c8e0f8255c04e49ce67e315f3701c794c3",
      "challenge_id": "ac-05926",
      "length": 104,
      "ok": true,
      "work": 1527
    },
    {
      "certificate_hash": "sha256:286564809cd06b751e4292056094f91cfd1acbc198c45f5ab8cedbe9bee8fa7c",
      "challenge_id": "ac-07320",
      "length": 104,
      "ok": true,
      "work": 1553
    },
    {
      "certificate_hash": "sha256:657360fedfd1d4b796883a3e529f4be1d87452bb8db0d01126eb65e81631527e",
      "challenge_id": "ac-00862",
      "length": 105,
      "ok": true,
      "work": 1511
    },
    {
      "certificate_hash": "sha256:97e8570bac63f45a2aead937c31996e9da075ad7f6be9b282eef46e7393fbb40",
      "challenge_id": "ac-01784",
      "length": 105,
      "ok": true,
      "work": 1513
    },
    {
      "certificate_hash": "sha256:a20dc5a4d91be9eb92f8d66f2c43b05a59a68d9015eac74e043a9ead1aa8bbce",
      "challenge_id": "ac-02022",
      "length": 105,
      "ok": true,
      "work": 1562
    },
    {
      "certificate_hash": "sha256:7b7e408b0aa2c2557cc36ff4f7e6348daa748e50c352f7b6b2f88592de8e1c63",
      "challenge_id": "ac-01626",
      "length": 106,
      "ok": true,
      "work": 1555
    },
    {
      "certificate_hash": "sha256:597652cca3e6f7c819afb42af6d8628724bc3925908e90480c453c132e5dd071",
      "challenge_id": "ac-01736",
      "length": 106,
      "ok": true,
      "work": 1538
    },
    {
      "certificate_hash": "sha256:bd9bfe448f60f302eac6b28968af404bb9eb62da2c08bfffb176ec45f5a4d61e",
      "challenge_id": "ac-07471",
      "length": 106,
      "ok": true,
      "work": 1696
    },
    {
      "certificate_hash": "sha256:d959701276032c20e2178ca7f498856fa8fc914f45b0e1eb82978b55792c57b3",
      "challenge_id": "ac-08508",
      "length": 106,
      "ok": true,
      "work": 1701
    },
    {
      "certificate_hash": "sha256:f537daa524501946699184c54a3447d9ba7415e362e4494f0ad4ce1933ce2f31",
      "challenge_id": "ac-05740",
      "length": 107,
      "ok": true,
      "work": 1469
    },
    {
      "certificate_hash": "sha256:11ed2b92f39f593d65e6aa072b656f3c32e37e101cccfbade7a988662bf1e189",
      "challenge_id": "ac-00223",
      "length": 108,
      "ok": true,
      "work": 1718
    },
    {
      "certificate_hash": "sha256:01737694375eebdb88eb8eaab9202c0acf50be1d12a07d97ba862bc98fc44817",
      "challenge_id": "ac-02372",
      "length": 108,
      "ok": true,
      "work": 1623
    },
    {
      "certificate_hash": "sha256:bfc1e72fb08b007ddf12ce8bfb28a40845f16596bd250072925fe3947c5f6036",
      "challenge_id": "ac-02881",
      "length": 108,
      "ok": true,
      "work": 1767
    },
    {
      "certificate_hash": "sha256:f5895cb664c75e12db46aac192fbc8f7c09726327b2047982507318e9c4df450",
      "challenge_id": "ac-04042",
      "length": 108,
      "ok": true,
      "work": 1535
    },
    {
      "certificate_hash": "sha256:ff8341c4a82961a4261fb3f5707be570f5434e2053bf04bd7bb58b22458a324a",
      "challenge_id": "ac-04638",
      "length": 108,
      "ok": true,
      "work": 1613
    },
    {
      "certificate_hash": "sha256:0b17446ad4aa5ba29d013868e528efc72da1fc359acfa94ace99e91bbf8c10b0",
      "challenge_id": "ac-06903",
      "length": 108,
      "ok": true,
      "work": 1680
    },
    {
      "certificate_hash": "sha256:2c21df45025225c322468947786c9f4ba18fb71c8fd3b77f62ab804aceafaa74",
      "challenge_id": "ac-03853",
      "length": 109,
      "ok": true,
      "work": 1495
    },
    {
      "certificate_hash": "sha256:f0d068cd66e5632bb239ef57f023fc7eb45ba52725a556ed6edde68aabeeb3ea",
      "challenge_id": "ac-06455",
      "length": 109,
      "ok": true,
      "work": 1768
    },
    {
      "certificate_hash": "sha256:6b7c81e76ff29dabbe790b670fcadee9d5a0687ded13d92d3c68f657196f8cf5",
      "challenge_id": "ac-00219",
      "length": 111,
      "ok": true,
      "work": 1700
    },
    {
      "certificate_hash": "sha256:1be9655ead6c9a980bd19b3521d9de12238056edec387a2d8e3b694d28a01b45",
      "challenge_id": "ac-00974",
      "length": 111,
      "ok": true,
      "work": 1590
    },
    {
      "certificate_hash": "sha256:7d6a50dbce1a7bdf6caa3e821270d6559fc3c31ca953228568df4df6ae18d8f3",
      "challenge_id": "ac-03777",
      "length": 111,
      "ok": true,
      "work": 1689
    },
    {
      "certificate_hash": "sha256:568838fe2011c9fbc639ce9477f1f07e944f941c53f07479c22513a193f1ecb5",
      "challenge_id": "ac-05146",
      "length": 111,
      "ok": true,
      "work": 1714
    },
    {
      "certificate_hash": "sha256:fa3c3bd61501938ca8c00b543dbf064c1644c7a4233feb79553a530faaa2c08d",
      "challenge_id": "ac-00317",
      "length": 112,
      "ok": true,
      "work": 1631
    },
    {
      "certificate_hash": "sha256:a806305ab9613215f300ef9b01ab596db56034b3d7d24ec596fb378ffe3425aa",
      "challenge_id": "ac-00828",
      "length": 112,
      "ok": true,
      "work": 1732
    },
    {
      "certificate_hash": "sha256:7aa41fd645300682f7a286f9cafcc4698d6b94af0c428a2f08819c0306363932",
      "challenge_id": "ac-01818",
      "length": 112,
      "ok": true,
      "work": 1631
    },
    {
      "certificate_hash": "sha256:9a72716d39c71b0ee2bb1c0ab85e72889c211a8d859fd654bc158977a3eeaa4b",
      "challenge_id": "ac-02440",
      "length": 112,
      "ok": true,
      "work": 1558
    },
    {
      "certificate_hash": "sha256:58489649b697e22e1d7ac1bc5a49d9ead29405792c250b1f325af5099a0e32d4",
      "challenge_id": "ac-02861",
      "length": 112,
      "ok": true,
      "work": 1747
    },
    {
      "certificate_hash": "sha256:b5cf5c4b99ac2394f77650076419f7620d1d2ba54a2d1149f4fcbd691f92e1c2",
      "challenge_id": "ac-06793",
      "length": 112,
      "ok": true,
      "work": 1726
    },
    {
      "certificate_hash": "sha256:0dc8387d7a86c53808f87f78e1f8c9a6268cfc597dced2be79f9f9d111cebea0",
      "challenge_id": "ac-08106",
      "length": 112,
      "ok": true,
      "work": 1611
    },
    {
      "certificate_hash": "sha256:b8b45ea8abe9b54cd54abc968291dc331cc49e9b07d58b2552f2a56c7fcfc8ba",
      "challenge_id": "ac-00673",
      "length": 113,
      "ok": true,
      "work": 1709
    },
    {
      "certificate_hash": "sha256:19b2eeb016896340ccbf02ccc4d1d56c407fc66feba9f9e014cd5ade4c178c26",
      "challenge_id": "ac-01075",
      "length": 113,
      "ok": true,
      "work": 1761
    },
    {
      "certificate_hash": "sha256:0acef2f86f7edc67cd9c8e3a1f2068420165aea622a91098392467fda71cd17c",
      "challenge_id": "ac-07701",
      "length": 113,
      "ok": true,
      "work": 1804
    },
    {
      "certificate_hash": "sha256:bf76d419c866861aaa5ab3c0778bd879f7c977c459d4f57541323a639d56f183",
      "challenge_id": "ac-04624",
      "length": 114,
      "ok": true,
      "work": 1765
    },
    {
      "certificate_hash": "sha256:0004cd533359af337873074db56aa7e28b167e5cd476919ca2b38d6f60b07d12",
      "challenge_id": "ac-07055",
      "length": 114,
      "ok": true,
      "work": 1931
    },
    {
      "certificate_hash": "sha256:a0659e8f5304819d55cb933d4cc7d78d8c94674ab7bdd0bc741f2cb565977366",
      "challenge_id": "ac-00331",
      "length": 115,
      "ok": true,
      "work": 1757
    },
    {
      "certificate_hash": "sha256:7bdb7987cee0a7c15d53378d4ef5ec5f4dc0baf5e1020b6ab1ec92c3e8a4e3fa",
      "challenge_id": "ac-04202",
      "length": 115,
      "ok": true,
      "work": 1833
    },
    {
      "certificate_hash": "sha256:bf649a83881dc7a6a397e667d2fc147e3dc1bfad962006b09f42f607673637cc",
      "challenge_id": "ac-09218",
      "length": 115,
      "ok": true,
      "work": 1754
    },
    {
      "certificate_hash": "sha256:ff31a26c50877da43ea4790f27cd95f4091d8a04282849097f754de8e9273ac8",
      "challenge_id": "ac-09590",
      "length": 115,
      "ok": true,
      "work": 1784
    },
    {
      "certificate_hash": "sha256:eefd1175ea460cb7c03a082d8a45133aeb0358b04643012bef13ef3a7630e37a",
      "challenge_id": "ac-00221",
      "length": 116,
      "ok": true,
      "work": 1847
    },
    {
      "certificate_hash": "sha256:d92741d77098c333373f125cb5a6da72d1070931361ed8493374543ba28a66e7",
      "challenge_id": "ac-05521",
      "length": 116,
      "ok": true,
      "work": 2123
    },
    {
      "certificate_hash": "sha256:d3703c794b94435ce11b6f6b8d1949f95dc499603406c0aa4ead2cc295b67dca",
      "challenge_id": "ac-06045",
      "length": 117,
      "ok": true,
      "work": 1745
    },
    {
      "certificate_hash": "sha256:c91928c05b9bd357d4d2bfea5d413c56f47c15a9c4eb7e290b9d8473ca243728",
      "challenge_id": "ac-07788",
      "length": 117,
      "ok": true,
      "work": 1741
    },
    {
      "certificate_hash": "sha256:0df1b7bada585b5da1ecdc8c6314b35b7dfc51e932f6ce302f588985ce8f983d",
      "challenge_id": "ac-02637",
      "length": 118,
      "ok": true,
      "work": 1958
    },
    {
      "certificate_hash": "sha256:87c4c5c236fe79d9e69b1b94c973f6c255a81fdfeca15abb90edb599600688ba",
      "challenge_id": "ac-07068",
      "length": 118,
      "ok": true,
      "work": 1742
    },
    {
      "certificate_hash": "sha256:efabbd2f37ff122bc26060d3a90b4eb0ccc355ccf2cc98d143fb001e446f9ead",
      "challenge_id": "ac-08998",
      "length": 118,
      "ok": true,
      "work": 1742
    },
    {
      "certificate_hash": "sha256:ea5bb64ad353705043b54dd9d74604b2b09786ea265ba417fa5fd5329b913050",
      "challenge_id": "ac-00620",
      "length": 119,
      "ok": true,
      "work": 1941
    },
    {
      "certificate_hash": "sha256:21e7d93a6f4d3fef5ab438193f97ab4ae2f512aeb98dfc9b192398b8ec3275c8",
      "challenge_id": "ac-01120",
      "length": 119,
      "ok": true,
      "work": 1941
    },
    {
      "certificate_hash": "sha256:11c493cec1ab2ea5a87f14b918f6a41c1895874be4211681bffbd85516a1bcc9",
      "challenge_id": "ac-02251",
      "length": 119,
      "ok": true,
      "work": 1902
    },
    {
      "certificate_hash": "sha256:591e6ec9536b11e2bd478ce38f6aca361bc62a049858a8cc2e1066e48972eaef",
      "challenge_id": "ac-02512",
      "length": 119,
      "ok": true,
      "work": 1785
    },
    {
      "certificate_hash": "sha256:6432d46582c134129846d85cb813b5419d807d4019dd3790faad33c87a274736",
      "challenge_id": "ac-03409",
      "length": 119,
      "ok": true,
      "work": 1744
    },
    {
      "certificate_hash": "sha256:dd45a593de500fbb79a144f20cf245b7088c7cf3d43ff3a9ec21651d388aee41",
      "challenge_id": "ac-03465",
      "length": 119,
      "ok": true,
      "work": 2010
    },
    {
      "certificate_hash": "sha256:c2e633714755b45633ec0dabb655f25ae01fa51e8f466226a0d1934a874bd737",
      "challenge_id": "ac-04285",
      "length": 119,
      "ok": true,
      "work": 1809
    },
    {
      "certificate_hash": "sha256:97960f1653cdd33970b0b321ae6d262ae8f4edf68d3b9dbdea886138124e597a",
      "challenge_id": "ac-07091",
      "length": 119,
      "ok": true,
      "work": 1766
    },
    {
      "certificate_hash": "sha256:1ece2ec874b4ab022f2516eeef032a989b0a8d90d29650922d35e6b43c96c26a",
      "challenge_id": "ac-07601",
      "length": 119,
      "ok": true,
      "work": 1844
    },
    {
      "certificate_hash": "sha256:fd66c4fcc9757f7e892cc19bac7cec62ef80658d22ac1cdae70d658548321a0c",
      "challenge_id": "ac-09327",
      "length": 119,
      "ok": true,
      "work": 1785
    },
    {
      "certificate_hash": "sha256:d71efa8e41d3c1b3bc73d5a895963013c0f9ae30a25351825b6200633afc0502",
      "challenge_id": "ac-01270",
      "length": 120,
      "ok": true,
      "work": 1704
    },
    {
      "certificate_hash": "sha256:7012784d331fb7a17c82139af1776bf7a09729b15e61652fe162f18cf105d82a",
      "challenge_id": "ac-04191",
      "length": 120,
      "ok": true,
      "work": 2361
    },
    {
      "certificate_hash": "sha256:0b9e595e94177f528e0439ead9db6dafe2256f8327b88defa65f03a79dbd543f",
      "challenge_id": "ac-04315",
      "length": 120,
      "ok": true,
      "work": 1751
    },
    {
      "certificate_hash": "sha256:88445817cc71d0ffd5b419e74752223e0ead5579b927e30451cf03e8362dd901",
      "challenge_id": "ac-00621",
      "length": 121,
      "ok": true,
      "work": 2041
    },
    {
      "certificate_hash": "sha256:170cfdd23bddb595d24093ff213ab46cf6dfe9f76b25549ff2e4ce1252a76382",
      "challenge_id": "ac-04051",
      "length": 121,
      "ok": true,
      "work": 1844
    },
    {
      "certificate_hash": "sha256:7b6f3fcc9dbf36c747a6574e330c0995fb74a44b4ca48df5bce7464e96575fdf",
      "challenge_id": "ac-04121",
      "length": 121,
      "ok": true,
      "work": 1759
    },
    {
      "certificate_hash": "sha256:6b1584bca5a3378fdd45e0e89b3a1b56375afdf5fed56ea18e6286b565183915",
      "challenge_id": "ac-05213",
      "length": 121,
      "ok": true,
      "work": 1954
    },
    {
      "certificate_hash": "sha256:e2bfd8fed92f65e74d99151b91434de22f0fb0f277db4d0ca720b99d024c4419",
      "challenge_id": "ac-05260",
      "length": 121,
      "ok": true,
      "work": 1992
    },
    {
      "certificate_hash": "sha256:a84833f0f6417236fc79d3b86d42412013410653fd7e515dd2485978a863bb41",
      "challenge_id": "ac-08054",
      "length": 121,
      "ok": true,
      "work": 1835
    },
    {
      "certificate_hash": "sha256:7906afe8d0af2f77a0701c0aea136365f8456e14c7f1867551670400644aefe8",
      "challenge_id": "ac-09696",
      "length": 121,
      "ok": true,
      "work": 1816
    },
    {
      "certificate_hash": "sha256:d1cbbf875a49e8158d176d399f025450d816db5e786fe4b7803f260ef14b88ff",
      "challenge_id": "ac-04854",
      "length": 122,
      "ok": true,
      "work": 1844
    },
    {
      "certificate_hash": "sha256:c2dba2d8f2752ca1e267fe66735fb4bbabfeae61529db57f442f5d3d3e1357a3",
      "challenge_id": "ac-07288",
      "length": 122,
      "ok": true,
      "work": 1816
    },
    {
      "certificate_hash": "sha256:b092760c72af5ea88b46a8a5541539c489cfc744a59f0c840a7aee6545682a08",
      "challenge_id": "ac-06449",
      "length": 123,
      "ok": true,
      "work": 1789
    },
    {
      "certificate_hash": "sha256:96d4feeb58067a48afa2e96b72c388e698ce4ee3a488290e4126742b0520e56c",
      "challenge_id": "ac-00058",
      "length": 124,
      "ok": true,
      "work": 2008
    },
    {
      "certificate_hash": "sha256:96b873b1a20051835f2e7175d74fbaea64a7bc81a9e0c400bb6f41b27c5db7ab",
      "challenge_id": "ac-01200",
      "length": 124,
      "ok": true,
      "work": 1907
    },
    {
      "certificate_hash": "sha256:b23b85bef7409775fed3a383761ca6f76e9900131b41faa5ec6260427314ac8d",
      "challenge_id": "ac-05129",
      "length": 124,
      "ok": true,
      "work": 1897
    },
    {
      "certificate_hash": "sha256:8f569fd1d4de02ebbb5308787c44ad1c1eb5c9eea596dd4a26a34f67cc59173c",
      "challenge_id": "ac-06175",
      "length": 124,
      "ok": true,
      "work": 2103
    },
    {
      "certificate_hash": "sha256:976a6c9810321bb460fa4f5134cb5ce44048b0d18be534401aa79f031d72f81a",
      "challenge_id": "ac-06432",
      "length": 124,
      "ok": true,
      "work": 1896
    },
    {
      "certificate_hash": "sha256:fc821735a8ff585339e011a2899affbd14c067b55864406d1c00c506d819fe26",
      "challenge_id": "ac-09311",
      "length": 124,
      "ok": true,
      "work": 2137
    },
    {
      "certificate_hash": "sha256:ebc783f03a1a231745a1eace2032406cc516358958f6c29b87a86d2674a1b385",
      "challenge_id": "ac-00545",
      "length": 125,
      "ok": true,
      "work": 2024
    },
    {
      "certificate_hash": "sha256:72cd47c1c29efd3ac88c9c9410a61061d5269ac313fa5c545e774504b11b6d5e",
      "challenge_id": "ac-01077",
      "length": 125,
      "ok": true,
      "work": 1766
    },
    {
      "certificate_hash": "sha256:f66bdbc580afc6a23519dd85e0063bf6b0c11ab3c1ba86362d503850f5900646",
      "challenge_id": "ac-01301",
      "length": 125,
      "ok": true,
      "work": 1953
    },
    {
      "certificate_hash": "sha256:d53fb3beecd47e4cb27349f3a71155b0cff33250432d977f54e80802acca6c35",
      "challenge_id": "ac-04603",
      "length": 125,
      "ok": true,
      "work": 2165
    },
    {
      "certificate_hash": "sha256:b1de8a2a49a97ab339455702110fe20974b1ce71acbc536ecee720b3c443f344",
      "challenge_id": "ac-06105",
      "length": 125,
      "ok": true,
      "work": 1872
    },
    {
      "certificate_hash": "sha256:355ba1668379aa2f53471f4c5a27aaf9e862463bc4fc87de1764da288e6ce7b0",
      "challenge_id": "ac-06607",
      "length": 125,
      "ok": true,
      "work": 1999
    },
    {
      "certificate_hash": "sha256:529e796a70cad9c8c7cfbee5964161942ff287a1da7de58061b032e60555601c",
      "challenge_id": "ac-07897",
      "length": 125,
      "ok": true,
      "work": 1965
    },
    {
      "certificate_hash": "sha256:26fbf06f4d9eed16254e5fe15f3c84ee5341b0e12c99df3b2fd1937b23aa9255",
      "challenge_id": "ac-01974",
      "length": 126,
      "ok": true,
      "work": 1900
    },
    {
      "certificate_hash": "sha256:d6e25a2f1904ca91cf7f8a6220281ee39bd602dfbc95dd413ab6d66c1e68d186",
      "challenge_id": "ac-02153",
      "length": 126,
      "ok": true,
      "work": 2134
    },
    {
      "certificate_hash": "sha256:6c8af815b7a28c402d41b0323d5fa68ce365620d66f3f6f29826c2276c861894",
      "challenge_id": "ac-03721",
      "length": 126,
      "ok": true,
      "work": 1972
    },
    {
      "certificate_hash": "sha256:e3e7b004243893a9b26b696f5c7e9c03f3713eb292284835201759ed6781bc00",
      "challenge_id": "ac-06040",
      "length": 127,
      "ok": true,
      "work": 1981
    },
    {
      "certificate_hash": "sha256:94e5ee0c49af2af1f20081764c9a5e9d2a9038b83aca24009e6efebc9fc61136",
      "challenge_id": "ac-07748",
      "length": 127,
      "ok": true,
      "work": 2147
    },
    {
      "certificate_hash": "sha256:7fd0bafd9bde01a883269d66ba716b0dbeba8f4aba6325d6acb2c5ec4c36fc64",
      "challenge_id": "ac-04319",
      "length": 128,
      "ok": true,
      "work": 1991
    },
    {
      "certificate_hash": "sha256:421679d55e304b81ecae8719c7f5b0a386697a162287e05d9986179b1006b03a",
      "challenge_id": "ac-05214",
      "length": 128,
      "ok": true,
      "work": 1902
    },
    {
      "certificate_hash": "sha256:73eec47fd35c19b958f38c59353554e9a2772b9914ed2ba8620f3cf65474f922",
      "challenge_id": "ac-08426",
      "length": 128,
      "ok": true,
      "work": 1976
    },
    {
      "certificate_hash": "sha256:65267597a62705b4e1710c8010aa1dd8b35a1a12aa10712a78a7e1ba45999b14",
      "challenge_id": "ac-01770",
      "length": 129,
      "ok": true,
      "work": 1720
    },
    {
      "certificate_hash": "sha256:3d52776c72d28914d71974c5b5510ecf76d3b25ed4f2e99be63e9884cc5be6a2",
      "challenge_id": "ac-04127",
      "length": 129,
      "ok": true,
      "work": 2010
    },
    {
      "certificate_hash": "sha256:de0879d2a34474e6b898ce29b33188f7acaf713c6c84e35c99816386b82d589e",
      "challenge_id": "ac-04690",
      "length": 130,
      "ok": true,
      "work": 1903
    },
    {
      "certificate_hash": "sha256:ad0ce3b6af8961f1a016d47eabb5d76cf1dbbe0dbe6d2cd892aadbad3f16bcff",
      "challenge_id": "ac-10095",
      "length": 130,
      "ok": true,
      "work": 1923
    },
    {
      "certificate_hash": "sha256:e5bb00268976a92c81ed7237f5977e56b854d3fb69cc701b1b49b0fdf22be8b3",
      "challenge_id": "ac-08382",
      "length": 131,
      "ok": true,
      "work": 1919
    },
    {
      "certificate_hash": "sha256:eb46470a1503e879be618b7c325658adac82165f4564cf972b600e925b4fd1f6",
      "challenge_id": "ac-00442",
      "length": 132,
      "ok": true,
      "work": 1958
    },
    {
      "certificate_hash": "sha256:2b3dd4bb6b0063817620cf4f7874ded362df1413342a399b68bf8b4ef75034cb",
      "challenge_id": "ac-00877",
      "length": 132,
      "ok": true,
      "work": 2005
    },
    {
      "certificate_hash": "sha256:690a71bdd09e66dcd81341097bdb75b191979ebb1890c6606c5fce7ce0dda249",
      "challenge_id": "ac-02432",
      "length": 132,
      "ok": true,
      "work": 2293
    },
    {
      "certificate_hash": "sha256:f86483db61f1250d05ae5c4d159ac442e60a1caafadec967a23524eeb35231f1",
      "challenge_id": "ac-04647",
      "length": 132,
      "ok": true,
      "work": 2025
    },
    {
      "certificate_hash": "sha256:eab14da596a6eec62b24122d3ca2533e70168f4c4bb5055611595a436366c3e0",
      "challenge_id": "ac-08451",
      "length": 132,
      "ok": true,
      "work": 2095
    },
    {
      "certificate_hash": "sha256:83f4c57ee8e14f7709f105bccdced66a91824208395882708873e7ad5f8925e7",
      "challenge_id": "ac-01376",
      "length": 133,
      "ok": true,
      "work": 1990
    },
    {
      "certificate_hash": "sha256:7e802a935d9119f6be1bb6d30551a1d9f6653f80f5ca9d5187a9802fc32ec4e9",
      "challenge_id": "ac-01443",
      "length": 133,
      "ok": true,
      "work": 1779
    },
    {
      "certificate_hash": "sha256:59103b00291a48a6959bf38a3ac859fb4c823e77119234df4e12270333f7c661",
      "challenge_id": "ac-07031",
      "length": 133,
      "ok": true,
      "work": 2087
    },
    {
      "certificate_hash": "sha256:cddbc97db8a8765d9835722602aca23520542f71b8d7888f216b48a049e47844",
      "challenge_id": "ac-07035",
      "length": 133,
      "ok": true,
      "work": 2006
    },
    {
      "certificate_hash": "sha256:f1d095b6a267ede4a70a408a3559ca8ed28cbc665f5aa39e262dbfa7189e7aac",
      "challenge_id": "ac-07481",
      "length": 133,
      "ok": true,
      "work": 2018
    },
    {
      "certificate_hash": "sha256:46e72629826f1b5f6a0eeb19c947ac5cf0cbe4649e39f44f9bf7f3623678e41f",
      "challenge_id": "ac-02143",
      "length": 134,
      "ok": true,
      "work": 2068
    },
    {
      "certificate_hash": "sha256:f30ee45e6579f21043af6b948779c81a04ee682e5f13e35442d58f22281cf5dd",
      "challenge_id": "ac-07386",
      "length": 134,
      "ok": true,
      "work": 2116
    },
    {
      "certificate_hash": "sha256:93860a59ad6a15e41a66a87447d4c717d4d4146c2c0451b3825cb477cbf974e1",
      "challenge_id": "ac-08312",
      "length": 134,
      "ok": true,
      "work": 1987
    },
    {
      "certificate_hash": "sha256:65659c6fce3040c0f92b20830b304b6475da4f8cf21a41a217c665aaa6105865",
      "challenge_id": "ac-00147",
      "length": 135,
      "ok": true,
      "work": 1786
    },
    {
      "certificate_hash": "sha256:43e6d5acee76ce0e00c8e4fedacc99ae76ba9dd8eba3a2935483b14ac5b9dcb5",
      "challenge_id": "ac-03694",
      "length": 135,
      "ok": true,
      "work": 2089
    },
    {
      "certificate_hash": "sha256:1942bd9e669965034ae5a163ee15ef727567e855e2dbe3b9bb392ef3ceef8712",
      "challenge_id": "ac-04383",
      "length": 135,
      "ok": true,
      "work": 2033
    },
    {
      "certificate_hash": "sha256:3385c962d2fab4ef8c4f5c5fab777408ba3aa7f957a34cd86a49740c62236a69",
      "challenge_id": "ac-04925",
      "length": 135,
      "ok": true,
      "work": 2022
    },
    {
      "certificate_hash": "sha256:4c74e5c05b90728fc59686e32efa69c5a871d5060e7e22150a49f55c2f1b63c0",
      "challenge_id": "ac-09245",
      "length": 135,
      "ok": true,
      "work": 2023
    },
    {
      "certificate_hash": "sha256:338b755a1f079cb814c35e17dd679c51d533b11728e765a40f3ecb7d38e99a4d",
      "challenge_id": "ac-10107",
      "length": 135,
      "ok": true,
      "work": 2027
    },
    {
      "certificate_hash": "sha256:648f6d9b62b585377dc5f9e8b28235528411d09c8a1d20e6fcaa9b1b2f251810",
      "challenge_id": "ac-02079",
      "length": 136,
      "ok": true,
      "work": 1995
    },
    {
      "certificate_hash": "sha256:b211ac239ab381dc741d8753599359bb7abcc4b9b6f828a8eb7d311c69dd7d00",
      "challenge_id": "ac-02454",
      "length": 136,
      "ok": true,
      "work": 2433
    },
    {
      "certificate_hash": "sha256:0ab345808b8ecf4e59df51482828bf52c55b762373df00bd55acdf84479a8062",
      "challenge_id": "ac-02518",
      "length": 136,
      "ok": true,
      "work": 2045
    },
    {
      "certificate_hash": "sha256:d7fc02159fca576a1d27d79ba890ec79f6dab9a4561bcb0359f268b33100982b",
      "challenge_id": "ac-06015",
      "length": 136,
      "ok": true,
      "work": 2846
    },
    {
      "certificate_hash": "sha256:8dfb7e4e857488a80383c2fb199221e74e2764d251f29287728f80ee320d6d3b",
      "challenge_id": "ac-04282",
      "length": 137,
      "ok": true,
      "work": 2083
    },
    {
      "certificate_hash": "sha256:4675ae041eddabab1976c4df219d20b9d6f0b328163eaf6143ca8c9bbdc51131",
      "challenge_id": "ac-05003",
      "length": 137,
      "ok": true,
      "work": 2235
    },
    {
      "certificate_hash": "sha256:383ca7bd14f8b7774b453d225c030257c6b56798d6b9745bf2fe426af933f936",
      "challenge_id": "ac-02200",
      "length": 138,
      "ok": true,
      "work": 2106
    },
    {
      "certificate_hash": "sha256:ae055a870d02db4c0492189dc770f3be6eae167972671e23720b9e41537c8b18",
      "challenge_id": "ac-05487",
      "length": 138,
      "ok": true,
      "work": 2222
    },
    {
      "certificate_hash": "sha256:e29b476e5671370db648e1af2d98ddaee7fc82137b3f85285c3b8c0e0d054bb0",
      "challenge_id": "ac-08521",
      "length": 138,
      "ok": true,
      "work": 2428
    },
    {
      "certificate_hash": "sha256:9bf5fbc474d45afe172409d86a3d041df2b714ea1559ffdbbd4cf01906c7f17b",
      "challenge_id": "ac-09904",
      "length": 138,
      "ok": true,
      "work": 2150
    },
    {
      "certificate_hash": "sha256:ffafc067b11fcfb360333231d714f8faced06a03bf695677324a04a5e0cd7da0",
      "challenge_id": "ac-00022",
      "length": 139,
      "ok": true,
      "work": 2062
    },
    {
      "certificate_hash": "sha256:6679394a1fa0aec5c68244eb0dd35128700603ae3103104273d7762b4a059e6c",
      "challenge_id": "ac-08260",
      "length": 139,
      "ok": true,
      "work": 2205
    },
    {
      "certificate_hash": "sha256:51b02485d47d01a1448bc811e8d2f4e138ed3dbeb42d1c1fba1ad1402b3276ec",
      "challenge_id": "ac-08376",
      "length": 139,
      "ok": true,
      "work": 2141
    },
    {
      "certificate_hash": "sha256:14ee3688f3215b21a7d037d50d04f93b627142c94c6e522e7c61d7da84a6df15",
      "challenge_id": "ac-01649",
      "length": 140,
      "ok": true,
      "work": 2210
    },
    {
      "certificate_hash": "sha256:74f93ec7a29a244808728b943b002ea25b12bf8f1b41e838fc585350e53b905f",
      "challenge_id": "ac-02041",
      "length": 140,
      "ok": true,
      "work": 2191
    },
    {
      "certificate_hash": "sha256:3596096a0a941fffcac1e1e2a87aa3f6fcc8bfcb70fe02500567b9ed15072889",
      "challenge_id": "ac-04627",
      "length": 140,
      "ok": true,
      "work": 2134
    },
    {
      "certificate_hash": "sha256:809c85eef7c892bf6f38dde1472d5a7037e359b957f5c14a4048233ca7070692",
      "challenge_id": "ac-05824",
      "length": 140,
      "ok": true,
      "work": 2207
    },
    {
      "certificate_hash": "sha256:fa3c32c1a518fc08560f47a2cb9c8b173e1b692f82a8982a7ba1faca14eec474",
      "challenge_id": "ac-07528",
      "length": 140,
      "ok": true,
      "work": 2116
    },
    {
      "certificate_hash": "sha256:3897756e60f47d5135a754b9a3311fd450e16d9f665040d63b16badd9f27786c",
      "challenge_id": "ac-07720",
      "length": 140,
      "ok": true,
      "work": 2294
    },
    {
      "certificate_hash": "sha256:4a8b3f90846688dd26c5e76af45d810ed9754212baf65c5a87ad8d0905233923",
      "challenge_id": "ac-08635",
      "length": 140,
      "ok": true,
      "work": 2143
    },
    {
      "certificate_hash": "sha256:7223b373b237c8b9aa5e24d988a1fbb33e653d1c3e70c260ca1d0ba3efdca0ab",
      "challenge_id": "ac-09176",
      "length": 140,
      "ok": true,
      "work": 2125
    },
    {
      "certificate_hash": "sha256:b9b0945ba6636b00d2f735cafac08093afef06b65777f8976bfd89b5b248e4b3",
      "challenge_id": "ac-00070",
      "length": 141,
      "ok": true,
      "work": 2276
    },
    {
      "certificate_hash": "sha256:43567a42d814d33ebec9fd3b78acf25c9d033abcfbe42cfdeac9a205f9042abd",
      "challenge_id": "ac-00551",
      "length": 141,
      "ok": true,
      "work": 2230
    },
    {
      "certificate_hash": "sha256:252814446714a2c3f2ece793faf86d8e12b5cf8f94e317e0e16e52001e85fc22",
      "challenge_id": "ac-03738",
      "length": 141,
      "ok": true,
      "work": 1968
    },
    {
      "certificate_hash": "sha256:c3e04f0e001f381ae82b00da9fb024b459aa3e2cf9ca2bc8e36428011fb7e487",
      "challenge_id": "ac-04978",
      "length": 141,
      "ok": true,
      "work": 2261
    },
    {
      "certificate_hash": "sha256:3f755710f3875133aace16e3fb1af11c463d6a0bedfc158657a623c6b62a51e1",
      "challenge_id": "ac-06210",
      "length": 141,
      "ok": true,
      "work": 2126
    },
    {
      "certificate_hash": "sha256:501dc0c60b842f437a01498107d293ef0f09815a5803f0a0c4e3e8c1d02957a3",
      "challenge_id": "ac-06833",
      "length": 141,
      "ok": true,
      "work": 2135
    },
    {
      "certificate_hash": "sha256:d0c6fc9a53f62b411f1adbb93287d939a8b676c7209fffd4437290fbbeeb1f39",
      "challenge_id": "ac-07633",
      "length": 141,
      "ok": true,
      "work": 2131
    },
    {
      "certificate_hash": "sha256:ab5c28cdfa0c8e8294dc3f95120ad6e185a2f79fe5df8eeced9f491b4eddd580",
      "challenge_id": "ac-09091",
      "length": 141,
      "ok": true,
      "work": 2841
    },
    {
      "certificate_hash": "sha256:4b1d7b198af578e922a84f4c62fc89f759d88ab678586c184367370b73e77847",
      "challenge_id": "ac-10045",
      "length": 141,
      "ok": true,
      "work": 2172
    },
    {
      "certificate_hash": "sha256:4b43078f7c6ee83b50995773fbeaedd0d6c2ea2d5fa3126493545f6c1558d49e",
      "challenge_id": "ac-09913",
      "length": 142,
      "ok": true,
      "work": 2152
    },
    {
      "certificate_hash": "sha256:dd2c6a1c49ac96baf34614bc83991769ae7477a055c0fc1c9ec37ac81bfe4a15",
      "challenge_id": "ac-06094",
      "length": 143,
      "ok": true,
      "work": 2338
    },
    {
      "certificate_hash": "sha256:67150bdd81e50e7f8716810bcec994c4f72ea4d4cb028ab1a84c467af8a58487",
      "challenge_id": "ac-06327",
      "length": 143,
      "ok": true,
      "work": 2230
    },
    {
      "certificate_hash": "sha256:c7ac5bdc5bf251c037dbfc89e701ade711fa305a345e0046287cb860680718db",
      "challenge_id": "ac-03547",
      "length": 144,
      "ok": true,
      "work": 2314
    },
    {
      "certificate_hash": "sha256:8d1066b005f997cf8c2681b7ddd33ae46b325dbd77c19bb983a63d575c08f4c1",
      "challenge_id": "ac-05026",
      "length": 144,
      "ok": true,
      "work": 2237
    },
    {
      "certificate_hash": "sha256:06e3ef89c1589369a5948b0c4c912f406b9ab876a65afd2749f56aa251016c49",
      "challenge_id": "ac-08533",
      "length": 144,
      "ok": true,
      "work": 2237
    },
    {
      "certificate_hash": "sha256:763f6a614bc06499a40bae7d100023baf82be8627bd0fd7f8b56cf3a1d0ba8ca",
      "challenge_id": "ac-01432",
      "length": 145,
      "ok": true,
      "work": 2224
    },
    {
      "certificate_hash": "sha256:3152192ddd137cda3920c1bcc848fc882ee06c5d18fcc3885905e29a885fe15b",
      "challenge_id": "ac-02526",
      "length": 145,
      "ok": true,
      "work": 2233
    },
    {
      "certificate_hash": "sha256:bc89b093b9e425b2a018104cf1ba93bd19d9a09d200f5ca03397376e467238d3",
      "challenge_id": "ac-03054",
      "length": 145,
      "ok": true,
      "work": 2194
    },
    {
      "certificate_hash": "sha256:111a2f510810348527ab17c867db28be403a7cac59d56c892eb3fdbd1723e80e",
      "challenge_id": "ac-04164",
      "length": 145,
      "ok": true,
      "work": 2256
    },
    {
      "certificate_hash": "sha256:e7bf83f4c65c3345c8ac2102d375b9127adb9c8cfedab34a924a510496c25c6a",
      "challenge_id": "ac-06230",
      "length": 145,
      "ok": true,
      "work": 2444
    },
    {
      "certificate_hash": "sha256:5491b7878dced228e276514194b36780958ae0b6cdb7e7112b3f2da1c984e476",
      "challenge_id": "ac-06272",
      "length": 145,
      "ok": true,
      "work": 2174
    },
    {
      "certificate_hash": "sha256:029fdf8b14a7e6ac86db26f48d22fb922a63ca1e674b137fd4e23707d3b5ad26",
      "challenge_id": "ac-06935",
      "length": 146,
      "ok": true,
      "work": 2276
    },
    {
      "certificate_hash": "sha256:03b5e1e689720b9262515d1e2cbaba777bb39173765d620c387ea35fd78203d2",
      "challenge_id": "ac-08516",
      "length": 146,
      "ok": true,
      "work": 2169
    },
    {
      "certificate_hash": "sha256:e599f0627753a07f741e3d4d2c965cbb2cc3028d8626a64ddccab614db2e5c2c",
      "challenge_id": "ac-08813",
      "length": 146,
      "ok": true,
      "work": 2212
    },
    {
      "certificate_hash": "sha256:bab75fd7ecb3b40b971474ed8e684c0379563fa43995230d68578b44aeed756b",
      "challenge_id": "ac-01838",
      "length": 147,
      "ok": true,
      "work": 2197
    },
    {
      "certificate_hash": "sha256:877dbfe98b9e3067ed94c563b25d1a054fda4b414b8bc25d8dc5a03c620f1b75",
      "challenge_id": "ac-02254",
      "length": 147,
      "ok": true,
      "work": 2289
    },
    {
      "certificate_hash": "sha256:c26c173152f9bb5672e64f8314adb22c70f2646d2fca38cb7cc34fb849d96377",
      "challenge_id": "ac-04678",
      "length": 147,
      "ok": true,
      "work": 2256
    },
    {
      "certificate_hash": "sha256:11054099a678e3d538b06f86ea560cec247fdd336568f037542a3041ac4541e0",
      "challenge_id": "ac-05964",
      "length": 147,
      "ok": true,
      "work": 2365
    },
    {
      "certificate_hash": "sha256:3bd4427f8a2d1c925e0164ac8566144a7c8eb52cef9dfc0099937e2faf19ef52",
      "challenge_id": "ac-08705",
      "length": 147,
      "ok": true,
      "work": 2328
    },
    {
      "certificate_hash": "sha256:add32df14e3a76c6208d5dc96cba4b01fc7432746ea73620c5910a9d3b69de24",
      "challenge_id": "ac-01216",
      "length": 148,
      "ok": true,
      "work": 2195
    },
    {
      "certificate_hash": "sha256:c7e35acf860dfeaa79f2a6727f8d4c16069a98f6370f07be9b404544b88ed645",
      "challenge_id": "ac-01833",
      "length": 148,
      "ok": true,
      "work": 2313
    },
    {
      "certificate_hash": "sha256:86460eb6c468fd035e7acf0c95a72210a3fa6766e7d472374baad1b54de52220",
      "challenge_id": "ac-00887",
      "length": 149,
      "ok": true,
      "work": 2294
    },
    {
      "certificate_hash": "sha256:f86844b2a0e00d74df82cf56ef260393c57e5e336a90ee492547ee5cc7130a51",
      "challenge_id": "ac-05821",
      "length": 149,
      "ok": true,
      "work": 2086
    },
    {
      "certificate_hash": "sha256:087d75cb9c754579a15894ec789d3f93d64dfe3f0b9965dd428d6436a8cd644d",
      "challenge_id": "ac-08726",
      "length": 149,
      "ok": true,
      "work": 2250
    },
    {
      "certificate_hash": "sha256:5e349845c048013ebec12dc8d5531caf52d807ec955b91703d61fb2656273461",
      "challenge_id": "ac-09034",
      "length": 149,
      "ok": true,
      "work": 2238
    },
    {
      "certificate_hash": "sha256:3688da80fa84fcfb381b6296211c9bc54f50650d374d8bd5116393f0c86d03ff",
      "challenge_id": "ac-02322",
      "length": 150,
      "ok": true,
      "work": 2153
    },
    {
      "certificate_hash": "sha256:449ee967b5536b14751acb643793dfa1f6dc5218b7ac48dcd534504c83bc74a5",
      "challenge_id": "ac-02632",
      "length": 150,
      "ok": true,
      "work": 2237
    },
    {
      "certificate_hash": "sha256:06a3ae59f275ad65f13a7241960eb4b5388a9b69f5c37af2f11066476b8d0526",
      "challenge_id": "ac-03751",
      "length": 150,
      "ok": true,
      "work": 2321
    },
    {
      "certificate_hash": "sha256:e54de9fb0a7a9344a9921f7ebfd9cebe4c57f90d71eb477435f171d702b0fa8f",
      "challenge_id": "ac-04163",
      "length": 150,
      "ok": true,
      "work": 2247
    },
    {
      "certificate_hash": "sha256:44ae5769f1dfbcf8aa86a51ddfeea24e8a2fee163f4f253c332201e9c3246d26",
      "challenge_id": "ac-08309",
      "length": 150,
      "ok": true,
      "work": 2259
    },
    {
      "certificate_hash": "sha256:406f957811c40457dcce59de1792738f2cfbf89a0a30de7d82db08b53fea2cfe",
      "challenge_id": "ac-08433",
      "length": 150,
      "ok": true,
      "work": 2314
    },
    {
      "certificate_hash": "sha256:2f491069dfe8f118adee7a4e129a83452c27667e6bc0b27b12f91da7aef9bb97",
      "challenge_id": "ac-09942",
      "length": 150,
      "ok": true,
      "work": 2307
    },
    {
      "certificate_hash": "sha256:7c98a9588957d3737aa24735e1c55ddb0a321a65bdbd0c8aaedf6eb6b48b9fba",
      "challenge_id": "ac-06874",
      "length": 151,
      "ok": true,
      "work": 2283
    },
    {
      "certificate_hash": "sha256:1066ce0887dc7da2baed0cc7834614c25699e1619284d076171b948bcefebec5",
      "challenge_id": "ac-09414",
      "length": 151,
      "ok": true,
      "work": 2296
    },
    {
      "certificate_hash": "sha256:d4bad1a3234f0a9e1680eb60eacdd284e3f59034f87a9effbb67eed8970e0aa3",
      "challenge_id": "ac-01337",
      "length": 152,
      "ok": true,
      "work": 2357
    },
    {
      "certificate_hash": "sha256:439fcce6693c0874372bc3b4b2806b66998de4388fad113dbd4665da5b305ea6",
      "challenge_id": "ac-01439",
      "length": 152,
      "ok": true,
      "work": 2451
    },
    {
      "certificate_hash": "sha256:67128cc65747e9799cf01ce36a831c52e36626bb48e7b55f1d73c882e940a545",
      "challenge_id": "ac-05563",
      "length": 152,
      "ok": true,
      "work": 2398
    },
    {
      "certificate_hash": "sha256:3be7ab853d939657592f2745ea7f921a97c6f469c45a50fc1ec6208fe7eaf580",
      "challenge_id": "ac-09293",
      "length": 152,
      "ok": true,
      "work": 2265
    },
    {
      "certificate_hash": "sha256:709344d53cbe65a8ecf96a3d0381ce0d56279f17baa64f3a9d4bd57c693719cb",
      "challenge_id": "ac-02342",
      "length": 153,
      "ok": true,
      "work": 2440
    },
    {
      "certificate_hash": "sha256:579b9d6a8171749d40896c3dc75e7ba78e2f425b5bb96689f308c129f9a62cbc",
      "challenge_id": "ac-04240",
      "length": 153,
      "ok": true,
      "work": 2366
    },
    {
      "certificate_hash": "sha256:35a8659a50759196725f8a0892ca17cfeab8c7cbdc8c4e00c291109f391c67e1",
      "challenge_id": "ac-04303",
      "length": 153,
      "ok": true,
      "work": 2331
    },
    {
      "certificate_hash": "sha256:9da5a7fbed105a2685afd8aa3e433e2e8257a8ad4e92f5fa3a565720c04b5da9",
      "challenge_id": "ac-05543",
      "length": 153,
      "ok": true,
      "work": 2398
    },
    {
      "certificate_hash": "sha256:32d5eec33aab67b80e5ac4c2433d1751628bd4b34eb990b36a0348fbeb547f5b",
      "challenge_id": "ac-06304",
      "length": 153,
      "ok": true,
      "work": 2397
    },
    {
      "certificate_hash": "sha256:af5c37ea53e8a400f8c2fcb2222476eeed5b37e65c55817168eee7ec31a2fe4b",
      "challenge_id": "ac-07219",
      "length": 153,
      "ok": true,
      "work": 2451
    },
    {
      "certificate_hash": "sha256:8297753deca662c2fe947b3464ca463a81adac10e7faebd9c45445caf7a65b34",
      "challenge_id": "ac-07817",
      "length": 153,
      "ok": true,
      "work": 2376
    },
    {
      "certificate_hash": "sha256:da83729e14740c6d77e3f8db515fad987fe1d0ab5e0e02316685ef36cbbc5870",
      "challenge_id": "ac-09993",
      "length": 153,
      "ok": true,
      "work": 2364
    },
    {
      "certificate_hash": "sha256:1e662ab86129bbfc905ed3077f01d4886ebd44c64ee5f4b1e18158427b247eea",
      "challenge_id": "ac-05970",
      "length": 154,
      "ok": true,
      "work": 2428
    },
    {
      "certificate_hash": "sha256:baf1a1cde70f47d0962e827f43d1954918488b35f5fcbb2cd0cbf178828c3441",
      "challenge_id": "ac-06526",
      "length": 154,
      "ok": true,
      "work": 2383
    },
    {
      "certificate_hash": "sha256:a7cf6bd7445027587012b48a2b3541beeda79c069ce078a66874936b72faef3f",
      "challenge_id": "ac-06754",
      "length": 154,
      "ok": true,
      "work": 2712
    },
    {
      "certificate_hash": "sha256:b283e7255e2d46ac591582f1b14c158f5f934a245b044190616c7cb6ceb07b45",
      "challenge_id": "ac-06782",
      "length": 154,
      "ok": true,
      "work": 2397
    },
    {
      "certificate_hash": "sha256:a7caab76d6b95ee07bb5768c3f25b9d481700acbb33fedbeadc3750b9b5ced47",
      "challenge_id": "ac-09173",
      "length": 154,
      "ok": true,
      "work": 2539
    },
    {
      "certificate_hash": "sha256:7f931350e48d99a44a7e74f060a7741c920a9a3e7649830d91b86e61b54c0141",
      "challenge_id": "ac-09246",
      "length": 154,
      "ok": true,
      "work": 2313
    },
    {
      "certificate_hash": "sha256:f22f9344ed67e90fe87f38a3e4998e4a85553607fb223afe698b1c5d29c5eb3f",
      "challenge_id": "ac-09562",
      "length": 154,
      "ok": true,
      "work": 2501
    },
    {
      "certificate_hash": "sha256:59bc585d1e4620d716567d3445b11dfa12b879c3f3cf2b3eb294b7f4bc78d693",
      "challenge_id": "ac-04438",
      "length": 155,
      "ok": true,
      "work": 2460
    },
    {
      "certificate_hash": "sha256:756ff248e7b79f04738e684b7d7ff30ecb6de05e1703aa5e2b5be7274e3f8c4d",
      "challenge_id": "ac-07759",
      "length": 155,
      "ok": true,
      "work": 2458
    },
    {
      "certificate_hash": "sha256:f24b7cf08bc06dc6c5327f6733558d599845994cad850da5a04ff79095ccec3b",
      "challenge_id": "ac-08626",
      "length": 155,
      "ok": true,
      "work": 2367
    },
    {
      "certificate_hash": "sha256:5bbc34a09ca86999a55a135eedbfc12ad92b0db8b047f2a4d4e529c450ce1164",
      "challenge_id": "ac-08785",
      "length": 155,
      "ok": true,
      "work": 2424
    },
    {
      "certificate_hash": "sha256:cc60f431b482c4826966dfaf7645eb5a10aab5bdeda37bcad84ca21f0d65d8db",
      "challenge_id": "ac-09647",
      "length": 156,
      "ok": true,
      "work": 2335
    },
    {
      "certificate_hash": "sha256:5f57782ff5d49770f55906df4d710903bcc552b9565b71b5a01418ac771a4ac4",
      "challenge_id": "ac-01091",
      "length": 157,
      "ok": true,
      "work": 2459
    },
    {
      "certificate_hash": "sha256:8112347fc1c99bec3017ee8a3c0c6cdb2c0ec2bfe195300c89e4c736a163b57c",
      "challenge_id": "ac-03249",
      "length": 157,
      "ok": true,
      "work": 2544
    },
    {
      "certificate_hash": "sha256:220862fd87d80d19586fad95818bc90cf06da93125001464ab871e248905fd4e",
      "challenge_id": "ac-03757",
      "length": 157,
      "ok": true,
      "work": 2456
    },
    {
      "certificate_hash": "sha256:285ae9acbdede1bb05f8867dc7a2f33d00cb80a3178ff5b1494ac725164113d3",
      "challenge_id": "ac-04062",
      "length": 157,
      "ok": true,
      "work": 3027
    },
    {
      "certificate_hash": "sha256:43ce0eb7a8adb968f90967c52901a7d20d549561fc118b2f46f148ae1939a1e6",
      "challenge_id": "ac-00212",
      "length": 158,
      "ok": true,
      "work": 2452
    },
    {
      "certificate_hash": "sha256:44ee030349a206d217baf7f4f7b5d9ba82c5430251f04f201c4391b504db7cb2",
      "challenge_id": "ac-02863",
      "length": 158,
      "ok": true,
      "work": 2444
    },
    {
      "certificate_hash": "sha256:8f9fbe0dc0bdcc46530b41e46ada7354f5dc31eb4be600c7b53e74e48f937d4f",
      "challenge_id": "ac-05686",
      "length": 158,
      "ok": true,
      "work": 2439
    },
    {
      "certificate_hash": "sha256:3bbe19f19416037f687993d43e1939b4401936e57c9c9945cd286e6e3fa1aea9",
      "challenge_id": "ac-07499",
      "length": 158,
      "ok": true,
      "work": 2507
    },
    {
      "certificate_hash": "sha256:da399843d181ec3761e3f0083dbc27709b26657968875e67b78460aa275233df",
      "challenge_id": "ac-00102",
      "length": 159,
      "ok": true,
      "work": 2466
    },
    {
      "certificate_hash": "sha256:2b5ff35d96cb12de0a3c769bdce09fbd5cefafff1ba9f85d1f0b700b1c2bf185",
      "challenge_id": "ac-00832",
      "length": 163,
      "ok": true,
      "work": 2528
    },
    {
      "certificate_hash": "sha256:7c769763a08fd09083624fdc22e8a0e5cf494d3e2d5867642c3430645c1bed7d",
      "challenge_id": "ac-04963",
      "length": 165,
      "ok": true,
      "work": 2727
    },
    {
      "certificate_hash": "sha256:b122ba1d5b6b00a5c1ca9347c32d185f07fb0fb1caa0aafa2387fb7b77208401",
      "challenge_id": "ac-09695",
      "length": 166,
      "ok": true,
      "work": 2834
    },
    {
      "certificate_hash": "sha256:4dcb7e291baeacad489c6f965274de6de377215a59765a344e4afef4cf238c1e",
      "challenge_id": "ac-05128",
      "length": 170,
      "ok": true,
      "work": 2691
    },
    {
      "certificate_hash": "sha256:9496dcbd2b35623c328d34f859b81373886f29b8a2b885adcead204bcfbde437",
      "challenge_id": "ac-03919",
      "length": 171,
      "ok": true,
      "work": 2319
    },
    {
      "certificate_hash": "sha256:5fe31dc1f3adc506ee27e81fd1569334910fa1cd6039d77042fc7e3c43c5a64f",
      "challenge_id": "ac-00732",
      "length": 172,
      "ok": true,
      "work": 2672
    },
    {
      "certificate_hash": "sha256:647dd86a044382427de32311b43132097e41ebd65dd116d2fe5ca20da28badf0",
      "challenge_id": "ac-01255",
      "length": 175,
      "ok": true,
      "work": 2702
    },
    {
      "certificate_hash": "sha256:e4d4c9179ee40443fda47824be791d7f025314b21eed3378f8d346d6ebdd9cfa",
      "challenge_id": "ac-04589",
      "length": 175,
      "ok": true,
      "work": 2818
    },
    {
      "certificate_hash": "sha256:a760d1b7f151d2160258550ca80c944ecd65e5f4127b9ac5df055da1e5b2b2d0",
      "challenge_id": "ac-07821",
      "length": 175,
      "ok": true,
      "work": 2727
    },
    {
      "certificate_hash": "sha256:9386ecd06bec7d8f2168f535b7397e37d3e6c599280dc66b32d2fee5755ee3e4",
      "challenge_id": "ac-00216",
      "length": 177,
      "ok": true,
      "work": 2762
    },
    {
      "certificate_hash": "sha256:44af2e6c86fd962566dff34c0fb9c0efc34aec9fd95e3fd88ae75e163e0405df",
      "challenge_id": "ac-07158",
      "length": 177,
      "ok": true,
      "work": 3308
    },
    {
      "certificate_hash": "sha256:f21e529967147f09bc9c019aac3ce696cb09d8e40d49202e47e0a2bfbf8e5ee7",
      "challenge_id": "ac-06424",
      "length": 178,
      "ok": true,
      "work": 2892
    },
    {
      "certificate_hash": "sha256:07c2393419b275d10f60b5837ab79a8c0752d4533c11f0f1c258ec51af19fb6c",
      "challenge_id": "ac-06478",
      "length": 179,
      "ok": true,
      "work": 2605
    },
    {
      "certificate_hash": "sha256:5af5e10ad3eb56f42ff0abad6945636d8ce872b2bd93a1368235801fd0b8dfb0",
      "challenge_id": "ac-04276",
      "length": 180,
      "ok": true,
      "work": 2588
    },
    {
      "certificate_hash": "sha256:5610ec58c030cc455e8133297d382556f7fa7a0aa02c210e0a8c04e5fce2e44b",
      "challenge_id": "ac-09355",
      "length": 180,
      "ok": true,
      "work": 2877
    },
    {
      "certificate_hash": "sha256:4e6e947fafec233136f0258db36b6ded5f2f7a23306affa1f9951667a9121b15",
      "challenge_id": "ac-06685",
      "length": 183,
      "ok": true,
      "work": 3060
    },
    {
      "certificate_hash": "sha256:dafb5ac63e35f16a3c718a812bb65a3229d2a9db861964fd6c4f1e42841fbd80",
      "challenge_id": "ac-07439",
      "length": 183,
      "ok": true,
      "work": 2792
    },
    {
      "certificate_hash": "sha256:c7f57ee0b1d630e2255d4ce3578e1399f3083fb84aced2a4f40450cc19b670ac",
      "challenge_id": "ac-07825",
      "length": 183,
      "ok": true,
      "work": 2959
    },
    {
      "certificate_hash": "sha256:0940242711f51ecd3b3990e7c5cda665c1a7773b4d6f49366815cd2b447ce837",
      "challenge_id": "ac-06969",
      "length": 184,
      "ok": true,
      "work": 3529
    },
    {
      "certificate_hash": "sha256:01d6445f7e4349f4d30f57fcb712f6461804f04f21c5b65c5687e04e1ce6c423",
      "challenge_id": "ac-08323",
      "length": 184,
      "ok": true,
      "work": 2862
    },
    {
      "certificate_hash": "sha256:eb2ca8cc4dd7a742dad76552a991c5f5612d6efe60beb857d677fe0c364fdbb4",
      "challenge_id": "ac-00071",
      "length": 186,
      "ok": true,
      "work": 3395
    },
    {
      "certificate_hash": "sha256:cb9bf685ebd6697a7db2ce4649ad4363f95b81ff49418742155dfa37af467f48",
      "challenge_id": "ac-06912",
      "length": 186,
      "ok": true,
      "work": 2882
    },
    {
      "certificate_hash": "sha256:da753c7337f6cefb35ddeed9e5770e8a186f2605b5e96bf000111ad10bba0177",
      "challenge_id": "ac-08924",
      "length": 190,
      "ok": true,
      "work": 2967
    },
    {
      "certificate_hash": "sha256:260b4260835aaed77db28d58317a8dafcb9430ad89c9b3b30df8bcdc6f1a920c",
      "challenge_id": "ac-01479",
      "length": 193,
      "ok": true,
      "work": 2961
    },
    {
      "certificate_hash": "sha256:073109a57c0b91acc6d6951ecfcbec707936332d4492b0b87bb7acb1f7bbeeae",
      "challenge_id": "ac-05995",
      "length": 193,
      "ok": true,
      "work": 3043
    },
    {
      "certificate_hash": "sha256:c25487a8a1c61d307be1af69c3b5652b437d65ae6e9d8dad6721e43d8c47eca9",
      "challenge_id": "ac-06323",
      "length": 194,
      "ok": true,
      "work": 2860
    },
    {
      "certificate_hash": "sha256:9a6d8563ac0451522a8d1e50bd6ee1caeb6cdac1f252ff17e1658c621c67b5a6",
      "challenge_id": "ac-01423",
      "length": 195,
      "ok": true,
      "work": 3027
    },
    {
      "certificate_hash": "sha256:ba776da80dffec0c5b3e7e5743099f2fee566ca1c5313ca600701a978b3a3fd5",
      "challenge_id": "ac-04034",
      "length": 195,
      "ok": true,
      "work": 3011
    },
    {
      "certificate_hash": "sha256:bcf9b15ba135bc3b4ad18e5bb7530b59a972f624f6d1e142d1fe14a23d632283",
      "challenge_id": "ac-04416",
      "length": 197,
      "ok": true,
      "work": 2916
    },
    {
      "certificate_hash": "sha256:9ef67ca1ac1f3bfcfb7fe6eb8c94b3b28dff30ecc773fb05abb3a6cbd9a9ab01",
      "challenge_id": "ac-05275",
      "length": 197,
      "ok": true,
      "work": 2836
    },
    {
      "certificate_hash": "sha256:0f6a628f4d6c497f5ffa7cf1d78bb3384a233cc42f7bd5ca1547ccaa1ffbbc3f",
      "challenge_id": "ac-03150",
      "length": 198,
      "ok": true,
      "work": 3054
    },
    {
      "certificate_hash": "sha256:5564c908f92d09ae2e303c475c932f5843eb6d8f505594a767bf8ea8817ec5d6",
      "challenge_id": "ac-09757",
      "length": 200,
      "ok": true,
      "work": 2937
    },
    {
      "certificate_hash": "sha256:616aa0dd6d1a62386b09b6b3b401b270a01b43eb8454976161172f8a1d37a77b",
      "challenge_id": "ac-09745",
      "length": 203,
      "ok": true,
      "work": 3139
    },
    {
      "certificate_hash": "sha256:7d70eed5806854351f3bf5dc76b386cf29d5175950fe057709fe0f39ef12b564",
      "challenge_id": "ac-03007",
      "length": 204,
      "ok": true,
      "work": 3030
    },
    {
      "certificate_hash": "sha256:fc3870aafac2edd7029f3eedd419459e6c7623952eccfd38b50e19a196994929",
      "challenge_id": "ac-06098",
      "length": 204,
      "ok": true,
      "work": 3255
    },
    {
      "certificate_hash": "sha256:32f77311f7fa73eed3653d62c5012e0f458d65fb264da5dc718581756e7fa452",
      "challenge_id": "ac-06452",
      "length": 204,
      "ok": true,
      "work": 2912
    },
    {
      "certificate_hash": "sha256:84defc0258ed9a8a642f272e00a146de01ff6911fd88b366435c59da65f45d45",
      "challenge_id": "ac-00766",
      "length": 205,
      "ok": true,
      "work": 2967
    },
    {
      "certificate_hash": "sha256:6d68a3bbbf3c3dfae24ed74e900c1eb53e17f6c6cae03db8ee066df8062285af",
      "challenge_id": "ac-08566",
      "length": 205,
      "ok": true,
      "work": 3287
    },
    {
      "certificate_hash": "sha256:f94f137930e8ce52012358c05cf4ee0026b46ecaf809ce0b9ad8887af9a47b21",
      "challenge_id": "ac-03519",
      "length": 208,
      "ok": true,
      "work": 3128
    },
    {
      "certificate_hash": "sha256:3119cafe28c8bf8636a2a81a464d07708b1d93022648c74d7d4a2d56de4db0d4",
      "challenge_id": "ac-03173",
      "length": 209,
      "ok": true,
      "work": 3094
    },
    {
      "certificate_hash": "sha256:f5cd59dc93086629e6cd4816f67d9affc6aed66a0ae84dccef6e2b963bd9392f",
      "challenge_id": "ac-06597",
      "length": 209,
      "ok": true,
      "work": 2846
    },
    {
      "certificate_hash": "sha256:9d98bb6446d65cf3ddafc80a9a37275f3f0db3526c32d5ecc75c57d82bfb5cbe",
      "challenge_id": "ac-09682",
      "length": 209,
      "ok": true,
      "work": 3068
    },
    {
      "certificate_hash": "sha256:eff676d951812ff8b53d876825ba91b83f8ee77b59ebe1a1a47f0c5fde4d7cf3",
      "challenge_id": "ac-00222",
      "length": 211,
      "ok": true,
      "work": 5525
    },
    {
      "certificate_hash": "sha256:eba41c65a161c268ccf28ca14566fdcc3347348d349f15687dba96c605cdd332",
      "challenge_id": "ac-00516",
      "length": 212,
      "ok": true,
      "work": 3202
    },
    {
      "certificate_hash": "sha256:5a5c882886cdcb4ea2dd9b5222d10905a6bdfd00855df7e92acea676f498e99b",
      "challenge_id": "ac-00286",
      "length": 213,
      "ok": true,
      "work": 2927
    },
    {
      "certificate_hash": "sha256:786d9507be1576e276deb626d080d02d2792a7f22e1c0d8c84d02338393919d3",
      "challenge_id": "ac-02331",
      "length": 213,
      "ok": true,
      "work": 3097
    },
    {
      "certificate_hash": "sha256:8f7ff5bdc69cdf6b81fa1e29ca8982ce002079498eb0e1a756a4e770efd31bec",
      "challenge_id": "ac-06857",
      "length": 213,
      "ok": true,
      "work": 3339
    },
    {
      "certificate_hash": "sha256:bab4e15aa6156f64febe65d84d0fab6100b30ef2ec754e02b5fabed54ceadb4a",
      "challenge_id": "ac-08941",
      "length": 215,
      "ok": true,
      "work": 3348
    },
    {
      "certificate_hash": "sha256:2a70e10a17ef5f026387a7fe8a3b9f971aec0b776d039d9ba1e0134c443766dd",
      "challenge_id": "ac-01961",
      "length": 217,
      "ok": true,
      "work": 3472
    },
    {
      "certificate_hash": "sha256:87b640ecb48395748dc4a65096071b4f7915f0dff76a398bcf90ccf942a439d4",
      "challenge_id": "ac-05259",
      "length": 217,
      "ok": true,
      "work": 3331
    },
    {
      "certificate_hash": "sha256:fada4b4b2132531fa893a6976ba5cac78c8e470407b3dd9965d899a81c47fea7",
      "challenge_id": "ac-07691",
      "length": 217,
      "ok": true,
      "work": 3246
    },
    {
      "certificate_hash": "sha256:2db1a7a8898b9052127325e3e08b753ea41c9dc00adb3af2d034407771fea19d",
      "challenge_id": "ac-09740",
      "length": 217,
      "ok": true,
      "work": 3798
    },
    {
      "certificate_hash": "sha256:736fff12c2ebd071d880318348788f1b98d4b6e2cb5845389e393b8dd0ce3160",
      "challenge_id": "ac-01860",
      "length": 218,
      "ok": true,
      "work": 3661
    },
    {
      "certificate_hash": "sha256:0b39eadfc6df4b2719ff79060b3f930c5cc34dd211fc9a1370d167476dc02878",
      "challenge_id": "ac-02243",
      "length": 219,
      "ok": true,
      "work": 3240
    },
    {
      "certificate_hash": "sha256:aa430472552136f6fb639cd36c93b7e474726eba36e0ce29877af4e43dcd758f",
      "challenge_id": "ac-03539",
      "length": 220,
      "ok": true,
      "work": 3379
    },
    {
      "certificate_hash": "sha256:6a0650a995255eb8945326a8dac24323d3942a6d19ef441ab970d5b887d1cc73",
      "challenge_id": "ac-08147",
      "length": 220,
      "ok": true,
      "work": 3313
    },
    {
      "certificate_hash": "sha256:9b6fcb864c7a523d0aa412ff71a9eb0133ed358dcfd48b4734d99294ef8149dc",
      "challenge_id": "ac-06961",
      "length": 221,
      "ok": true,
      "work": 3316
    },
    {
      "certificate_hash": "sha256:be442653b3410973b0f3a327ef21275a6b66c99cfd9925aba2c27abb596af993",
      "challenge_id": "ac-01543",
      "length": 222,
      "ok": true,
      "work": 3213
    },
    {
      "certificate_hash": "sha256:7201da7c677eabc623b6ca99608c93f9868d6b9d0a1b77b110692f5055801aab",
      "challenge_id": "ac-05841",
      "length": 222,
      "ok": true,
      "work": 3503
    },
    {
      "certificate_hash": "sha256:1f7d2886c6fa433d44d911635fe94b4e7dffdd9987e1a180044d17e77ce8f241",
      "challenge_id": "ac-07843",
      "length": 223,
      "ok": true,
      "work": 3503
    },
    {
      "certificate_hash": "sha256:478e9798e1e3fdb3ed49886adeee2c9030654bfa0d4da284ddc764d74319e580",
      "challenge_id": "ac-09747",
      "length": 223,
      "ok": true,
      "work": 3470
    },
    {
      "certificate_hash": "sha256:3c18cef74fb006750db032e8dc9bbf30b45839ac7f7a068ace5bc18ffc5e9bec",
      "challenge_id": "ac-02894",
      "length": 224,
      "ok": true,
      "work": 3508
    },
    {
      "certificate_hash": "sha256:7fca3d7a0146b59ee9456d2f8411b5c4835ae7173ef70cd41c828e881a960231",
      "challenge_id": "ac-09180",
      "length": 224,
      "ok": true,
      "work": 3497
    },
    {
      "certificate_hash": "sha256:42f99c62b37db5ff0a4df1068b61f49ed4c4ca331926f1de03aa995f1e7752aa",
      "challenge_id": "ac-05775",
      "length": 226,
      "ok": true,
      "work": 3549
    },
    {
      "certificate_hash": "sha256:37a022813fbc808e045ededce6e547d7e1e6994ee1af2e78a09909198bed09aa",
      "challenge_id": "ac-00547",
      "length": 227,
      "ok": true,
      "work": 3649
    },
    {
      "certificate_hash": "sha256:a9b287e1b16db025b2d43678974f4fb85620c1ebd9fb725b8e3bb042a9a53651",
      "challenge_id": "ac-07923",
      "length": 227,
      "ok": true,
      "work": 3600
    },
    {
      "certificate_hash": "sha256:9817371e6a678c0bd4396b00290261ef54365a9ad99dc4180be4c145252c89d6",
      "challenge_id": "ac-03652",
      "length": 229,
      "ok": true,
      "work": 3553
    },
    {
      "certificate_hash": "sha256:058b2f52d5802492fd922ccf7aec7bc3bf1260c119272dc4ff6b18830430ea8d",
      "challenge_id": "ac-04437",
      "length": 229,
      "ok": true,
      "work": 3832
    },
    {
      "certificate_hash": "sha256:02c2f7a5bceaf866920a1b220f4c55f023930c6b6fc493b4e9085c213833563c",
      "challenge_id": "ac-05327",
      "length": 229,
      "ok": true,
      "work": 3409
    },
    {
      "certificate_hash": "sha256:82d8cd0426ccd01b18ba535db3b4749af55363ba042827483afe2a4d3faddc9f",
      "challenge_id": "ac-07774",
      "length": 229,
      "ok": true,
      "work": 3590
    },
    {
      "certificate_hash": "sha256:431d621222b218bb8a8aff81256ada20d73b11019540efff05139a4b201425b2",
      "challenge_id": "ac-04902",
      "length": 230,
      "ok": true,
      "work": 3683
    },
    {
      "certificate_hash": "sha256:c5a3fda0dcd936269e70720aa17f393722d2b8250902b01de32f3be232040947",
      "challenge_id": "ac-06311",
      "length": 232,
      "ok": true,
      "work": 3710
    },
    {
      "certificate_hash": "sha256:557d6a0264416f064c8b523d2479da1c6a3f1035bbf311a8462a0f32be3649ce",
      "challenge_id": "ac-08151",
      "length": 232,
      "ok": true,
      "work": 3382
    },
    {
      "certificate_hash": "sha256:2881c41d18ab98c7567e11bfebb3a218f80c94f890e9c1fe00be393d5f88aa0e",
      "challenge_id": "ac-08241",
      "length": 232,
      "ok": true,
      "work": 3685
    },
    {
      "certificate_hash": "sha256:190c67dffaa7258693750845ae55cde0de6bcbebe31c918bb7f2fbed67450384",
      "challenge_id": "ac-05229",
      "length": 233,
      "ok": true,
      "work": 3965
    },
    {
      "certificate_hash": "sha256:bc9d950e1fea707573a5e106ef5b75c1d703abaa74c3ef19b3a3ad0df15af2dd",
      "challenge_id": "ac-06892",
      "length": 235,
      "ok": true,
      "work": 3784
    },
    {
      "certificate_hash": "sha256:dd2248ddc5a7bb004ef178291fd06673edbb0f4bc489e5274cc93f5f358cc8ba",
      "challenge_id": "ac-04094",
      "length": 238,
      "ok": true,
      "work": 4157
    },
    {
      "certificate_hash": "sha256:e445c028583f9bce9a427ed07f8edb96d17f1f91a3fe6b007e7e3a24e5b56a7b",
      "challenge_id": "ac-05392",
      "length": 238,
      "ok": true,
      "work": 3602
    },
    {
      "certificate_hash": "sha256:9954f7b2e6fa28ab1c2bc67b494b14ad396479eaa378a5b4be5dffeb8e18b3b7",
      "challenge_id": "ac-01058",
      "length": 239,
      "ok": true,
      "work": 3632
    },
    {
      "certificate_hash": "sha256:7687445404780177ed14858f6f7dfa1b481e1c7308dcf2144f73d3be192a21dd",
      "challenge_id": "ac-05149",
      "length": 240,
      "ok": true,
      "work": 4836
    },
    {
      "certificate_hash": "sha256:39919c02ad223bbaca40ff0e5543bb7c6ca51aad00c8fa484fc18fbc7a101678",
      "challenge_id": "ac-06869",
      "length": 245,
      "ok": true,
      "work": 3635
    },
    {
      "certificate_hash": "sha256:6c2a6c9d53d201f41447ae6489e69955245bbb32823ef5858ef2f9424772ed19",
      "challenge_id": "ac-09070",
      "length": 245,
      "ok": true,
      "work": 3517
    },
    {
      "certificate_hash": "sha256:9d1ccf804cf89680fb4071bfc970835dfd976d844f3fd13e66336f355a105292",
      "challenge_id": "ac-05124",
      "length": 247,
      "ok": true,
      "work": 3807
    },
    {
      "certificate_hash": "sha256:7337f5994a166fc13827909a33fd7586f51d8a850de3d2ff53b3e053af17fcb0",
      "challenge_id": "ac-07289",
      "length": 247,
      "ok": true,
      "work": 3532
    },
    {
      "certificate_hash": "sha256:9f0d2cb8af8de8a97f7ddde8647c86f6f58480365eb5db1761b7af4420b35b16",
      "challenge_id": "ac-00135",
      "length": 248,
      "ok": true,
      "work": 3906
    },
    {
      "certificate_hash": "sha256:c0db7bed729706674426c58df819ef8c4edab3e346f8e3647b7169dffcaac5b5",
      "challenge_id": "ac-06752",
      "length": 248,
      "ok": true,
      "work": 3799
    }
  ]
}
```

## `submission/ac/part-02.txt`

Solution lines: 500. Bytes: 561483. sha256: `26d3286a30bcd3c6d0db3d2922e52dde432d67b9e64aa956961012eb62d7db06`. Exit code: 0.

```json
{
  "accepted": true,
  "results": [
    {
      "certificate_hash": "sha256:00af9e5adf4e10dc6b3ef9bf8868ff1db9956f0d5998a6a95f5851d5766cd137",
      "challenge_id": "ac-00182",
      "length": 249,
      "ok": true,
      "work": 3751
    },
    {
      "certificate_hash": "sha256:44df51f8cac76286f426afac6d4badf4c541934a63b7306827ba759be191628e",
      "challenge_id": "ac-05326",
      "length": 249,
      "ok": true,
      "work": 3882
    },
    {
      "certificate_hash": "sha256:929cde2238aad9d0292895e4d5837b5e5b4e0fbe4d648474d2f09b780f406d89",
      "challenge_id": "ac-08582",
      "length": 249,
      "ok": true,
      "work": 3999
    },
    {
      "certificate_hash": "sha256:aa364b02b3d575a460f52f652bf952ccc5a78dd7ef6c6c1f7a81b3aa9af10b69",
      "challenge_id": "ac-09854",
      "length": 251,
      "ok": true,
      "work": 4005
    },
    {
      "certificate_hash": "sha256:bf171af0dc3c1bf279912977e38e203b4e4d76c704241ff498a54548e73ab831",
      "challenge_id": "ac-03246",
      "length": 252,
      "ok": true,
      "work": 3677
    },
    {
      "certificate_hash": "sha256:0cf917fcd54e494937042bb073196abce7e285a06a774b221eee44172b2997be",
      "challenge_id": "ac-08727",
      "length": 253,
      "ok": true,
      "work": 3669
    },
    {
      "certificate_hash": "sha256:5191bf59525eed8af4aeb631b6640d0e37fbf2663afa3afd4bb520f243833ee4",
      "challenge_id": "ac-04237",
      "length": 255,
      "ok": true,
      "work": 3932
    },
    {
      "certificate_hash": "sha256:9f435affbe594d59422470a310df81279e5ad685082d7607e2a56afead041f2c",
      "challenge_id": "ac-02909",
      "length": 256,
      "ok": true,
      "work": 3773
    },
    {
      "certificate_hash": "sha256:2cad45fa404daec9979f6a36aa4946c162ce8813a1934651d0b6c26d74e77efe",
      "challenge_id": "ac-02253",
      "length": 258,
      "ok": true,
      "work": 4130
    },
    {
      "certificate_hash": "sha256:54ef75c23ef3ffd66e7e015b135388ec6a45cf88c151c1c9b972d391168ffa15",
      "challenge_id": "ac-00233",
      "length": 259,
      "ok": true,
      "work": 4730
    },
    {
      "certificate_hash": "sha256:00b45cfc393e446c03a1534c9d0ae5e9b93cd08f9be5a4dac3b34d002b88428a",
      "challenge_id": "ac-06122",
      "length": 262,
      "ok": true,
      "work": 3632
    },
    {
      "certificate_hash": "sha256:0a9e23c04e88efb05e0ce528ac66f757012486c2eea890e5da06800f411a55bd",
      "challenge_id": "ac-00383",
      "length": 264,
      "ok": true,
      "work": 4426
    },
    {
      "certificate_hash": "sha256:b2fba5e39223534701c4a47f8e15382770010926fe39f18cc515f6b06e0b77df",
      "challenge_id": "ac-06476",
      "length": 264,
      "ok": true,
      "work": 3970
    },
    {
      "certificate_hash": "sha256:b41377ceecd2f25cd2266c5f8ce7de08383c4a6968ecf3b31e8ee967536e5fde",
      "challenge_id": "ac-06281",
      "length": 265,
      "ok": true,
      "work": 4248
    },
    {
      "certificate_hash": "sha256:a23b7838db9d6d51f35ee335139a498d105bf1f950b61317d401da4580034280",
      "challenge_id": "ac-08929",
      "length": 265,
      "ok": true,
      "work": 4239
    },
    {
      "certificate_hash": "sha256:e67db7815db8e4e319cc7be81300211eda772a81e631880e702c5c048284d731",
      "challenge_id": "ac-04101",
      "length": 266,
      "ok": true,
      "work": 4947
    },
    {
      "certificate_hash": "sha256:7f23e8ff34dea7f340ef1e6cae05dc81caab4ac7f700b9c35f30fa3015e7a108",
      "challenge_id": "ac-01738",
      "length": 267,
      "ok": true,
      "work": 5673
    },
    {
      "certificate_hash": "sha256:ace32e9f134fa19ef0b4b27b73ae73264a0800abfd4ff0184e9b06bc45e5dc12",
      "challenge_id": "ac-03562",
      "length": 267,
      "ok": true,
      "work": 3860
    },
    {
      "certificate_hash": "sha256:4742fe4c42e7b4e99436c57a06944386b5561a85280f6e6cc97f4e1180fca748",
      "challenge_id": "ac-06178",
      "length": 269,
      "ok": true,
      "work": 4683
    },
    {
      "certificate_hash": "sha256:d77c598e916e8d41c65b026b9e790c13f640851a246de41fbe8ebcc8fe24d43a",
      "challenge_id": "ac-01031",
      "length": 270,
      "ok": true,
      "work": 5239
    },
    {
      "certificate_hash": "sha256:87d23ad7131b3ef8075b10361195b86ca5c81c6a84a16ccc8383fee00bbd398a",
      "challenge_id": "ac-04404",
      "length": 273,
      "ok": true,
      "work": 4008
    },
    {
      "certificate_hash": "sha256:5804b1ac57de4d60860f012835761ddf5d454e741ce9d34866be1c7cd91d326e",
      "challenge_id": "ac-09382",
      "length": 273,
      "ok": true,
      "work": 4374
    },
    {
      "certificate_hash": "sha256:4529602b0827a306fe11df2f9792206155e9bc7a9db19f55f1f64199dd3add7a",
      "challenge_id": "ac-08343",
      "length": 274,
      "ok": true,
      "work": 4378
    },
    {
      "certificate_hash": "sha256:f69de8a602c22017eba3cf927af9fcc9dd1f4e069818c1401ef1250ce3261859",
      "challenge_id": "ac-03533",
      "length": 275,
      "ok": true,
      "work": 4064
    },
    {
      "certificate_hash": "sha256:62353a25289e864e04bce38b0c2298b6e4d84153610a16ac886762539bf083e0",
      "challenge_id": "ac-04869",
      "length": 276,
      "ok": true,
      "work": 4425
    },
    {
      "certificate_hash": "sha256:96f8fbf60f3a68ce9604865a742d17c4a378688ad85d5615b5a3b56c20ee40b6",
      "challenge_id": "ac-05168",
      "length": 276,
      "ok": true,
      "work": 4416
    },
    {
      "certificate_hash": "sha256:9bcf8f2f9e8108df2682a650eb5b3b48782e32718b287fd0c3cb9c54708b723b",
      "challenge_id": "ac-09406",
      "length": 276,
      "ok": true,
      "work": 4620
    },
    {
      "certificate_hash": "sha256:ee3ee937f39cfe0043799e7fd0b30bee61d48def4832ad4201d8df9148e4c47f",
      "challenge_id": "ac-00942",
      "length": 278,
      "ok": true,
      "work": 4059
    },
    {
      "certificate_hash": "sha256:c6100b5935667f9944b19630578642e0a1c921103a17f5481bff5cb2406dbc2b",
      "challenge_id": "ac-05195",
      "length": 279,
      "ok": true,
      "work": 4360
    },
    {
      "certificate_hash": "sha256:b8e1f36cd532d98d12ff03ed4035564b96d93ad18473d36c62ced06b36d43d66",
      "challenge_id": "ac-06527",
      "length": 279,
      "ok": true,
      "work": 4026
    },
    {
      "certificate_hash": "sha256:89f47216883bb1d05e3ebd626b8dff89e7ab112cb19263cc9a3774aca2d18a2a",
      "challenge_id": "ac-06975",
      "length": 279,
      "ok": true,
      "work": 4197
    },
    {
      "certificate_hash": "sha256:8dcc6039da5922d4fb399e348a20a40cd21da09a0ecf352b44e8ce5dd3438b37",
      "challenge_id": "ac-00356",
      "length": 280,
      "ok": true,
      "work": 4106
    },
    {
      "certificate_hash": "sha256:2270540f728eb09edc1e94309b4ff7c236c79e91900a777ff339e50837dea25a",
      "challenge_id": "ac-04844",
      "length": 281,
      "ok": true,
      "work": 4049
    },
    {
      "certificate_hash": "sha256:b85d879502de663b8e0af16c1aaaf82a86e5c1074ea7f8acec0736f156fa53c5",
      "challenge_id": "ac-06591",
      "length": 281,
      "ok": true,
      "work": 5786
    },
    {
      "certificate_hash": "sha256:5aa5d47a39f738670821a210599c41defe0ce52b4a19e6f42de7f5f07d4a8d93",
      "challenge_id": "ac-00042",
      "length": 282,
      "ok": true,
      "work": 4676
    },
    {
      "certificate_hash": "sha256:4dbfcb8734de51c5d4fe49112a0c507a89622ce6a756618670ccf5626a198747",
      "challenge_id": "ac-04485",
      "length": 283,
      "ok": true,
      "work": 4277
    },
    {
      "certificate_hash": "sha256:86cd401ad02da80c47c7742a0c08faa13da3252c1d730d5302d1622c69049892",
      "challenge_id": "ac-05281",
      "length": 283,
      "ok": true,
      "work": 4680
    },
    {
      "certificate_hash": "sha256:203d12e632676c3835e56f3d3b3fe750427383dda78c19aa34904f7e310bfd1d",
      "challenge_id": "ac-01993",
      "length": 286,
      "ok": true,
      "work": 4356
    },
    {
      "certificate_hash": "sha256:63ac1bfe7ade29b7b0b57cce32ad9da34eff2130df58a604f91486d8a20890bd",
      "challenge_id": "ac-02673",
      "length": 286,
      "ok": true,
      "work": 4762
    },
    {
      "certificate_hash": "sha256:3c02982e022e7dbeb9e6c1c0315781e628548ec7acb7685972f6ad11b425dfa9",
      "challenge_id": "ac-05086",
      "length": 286,
      "ok": true,
      "work": 5393
    },
    {
      "certificate_hash": "sha256:5e976738a32481ef7aecf8a26e39975469ad0a7db4c02a9ac8d2a82150069dad",
      "challenge_id": "ac-05951",
      "length": 287,
      "ok": true,
      "work": 4219
    },
    {
      "certificate_hash": "sha256:e401cc39f5be3656bd1ed62d2091abc52358141bccecd12e3422d4388b800b50",
      "challenge_id": "ac-04583",
      "length": 288,
      "ok": true,
      "work": 4618
    },
    {
      "certificate_hash": "sha256:a2c4b230e796fa2ae28ce643905c2b6aadd8b539f02688a7e9957f75b1e4e620",
      "challenge_id": "ac-03609",
      "length": 289,
      "ok": true,
      "work": 4935
    },
    {
      "certificate_hash": "sha256:57ba1e95d8cc559dfc1b75aeabe01cc0c24478cb19d359a9288bd3d1866517ff",
      "challenge_id": "ac-01530",
      "length": 290,
      "ok": true,
      "work": 4721
    },
    {
      "certificate_hash": "sha256:742728bce4cd3a8426160e2a8706ab8f3017da157ff7b282f74b77be082bbf26",
      "challenge_id": "ac-02397",
      "length": 290,
      "ok": true,
      "work": 4570
    },
    {
      "certificate_hash": "sha256:f1819bfd5b3e7136a4cce5bf0e36701a8b5e9aa69bf8425954328d4b8a5c62d4",
      "challenge_id": "ac-01095",
      "length": 291,
      "ok": true,
      "work": 4222
    },
    {
      "certificate_hash": "sha256:e17eee8db35c465694fe872f896c4ad064b7f8079cfbb1bf5d381582147b99f6",
      "challenge_id": "ac-07564",
      "length": 291,
      "ok": true,
      "work": 4273
    },
    {
      "certificate_hash": "sha256:10d96d2e420218b021ea11fd34850505b660a94fe441c2b60159f8861e32ffa5",
      "challenge_id": "ac-00980",
      "length": 292,
      "ok": true,
      "work": 4319
    },
    {
      "certificate_hash": "sha256:447b48b323f0e1e8e2b07f87b4f9cd2e6611bb6a7ae7dcef573591c8d62bb36e",
      "challenge_id": "ac-01848",
      "length": 294,
      "ok": true,
      "work": 4352
    },
    {
      "certificate_hash": "sha256:fee5585f6056972280781c048de8f771979e4f66f0e3445713d0f668e841df73",
      "challenge_id": "ac-03133",
      "length": 294,
      "ok": true,
      "work": 4423
    },
    {
      "certificate_hash": "sha256:654ad27706f466e9c56799852e424dc9577021d369d7fc4a941f57be137e47e0",
      "challenge_id": "ac-04798",
      "length": 296,
      "ok": true,
      "work": 4869
    },
    {
      "certificate_hash": "sha256:183d6ecdb2073df6646595dfd2241fbfbf21333c1a764587a7b5d80ed9615582",
      "challenge_id": "ac-05500",
      "length": 296,
      "ok": true,
      "work": 4590
    },
    {
      "certificate_hash": "sha256:6137b25805b67306eee4aa96a92281cb9ff1b32395303e504724026088f1c972",
      "challenge_id": "ac-02787",
      "length": 297,
      "ok": true,
      "work": 5149
    },
    {
      "certificate_hash": "sha256:6cf8d98953633d8d11b8b919f2668a21df07691789ca4f62a7e896519f7a66fb",
      "challenge_id": "ac-04946",
      "length": 297,
      "ok": true,
      "work": 4791
    },
    {
      "certificate_hash": "sha256:79fda04dab57f3414f217aeda7ee66214b530d9633efa00c3ca08721f4cb1bf1",
      "challenge_id": "ac-06236",
      "length": 298,
      "ok": true,
      "work": 4415
    },
    {
      "certificate_hash": "sha256:3a35187e20b528fb53b2637ef63c06d05b8ca3e1b324082e1101923ffc21e891",
      "challenge_id": "ac-06019",
      "length": 299,
      "ok": true,
      "work": 5390
    },
    {
      "certificate_hash": "sha256:8cc4702d7fadcc814f8e89441f640ad7647917ec0992894ae48bb11e754bffc5",
      "challenge_id": "ac-06183",
      "length": 299,
      "ok": true,
      "work": 4956
    },
    {
      "certificate_hash": "sha256:180494445daab1355def8475ffda69c0490c55aeccf99c0f8b3fe62938e6f3f9",
      "challenge_id": "ac-05353",
      "length": 302,
      "ok": true,
      "work": 4476
    },
    {
      "certificate_hash": "sha256:264d0e4030da34de12526d275b5f558aa794fcdd03cd3040efa583546e9d3823",
      "challenge_id": "ac-04464",
      "length": 304,
      "ok": true,
      "work": 4987
    },
    {
      "certificate_hash": "sha256:9ed5c94e4c0d129bed0652b5a98dc1fceb80d1c3c32905f869916e1c7d38a7b1",
      "challenge_id": "ac-07648",
      "length": 307,
      "ok": true,
      "work": 4999
    },
    {
      "certificate_hash": "sha256:7245b5c0384a8aefb20f617dafb831c6baa7eb416ac490610c3c4efe7323acae",
      "challenge_id": "ac-07853",
      "length": 307,
      "ok": true,
      "work": 5014
    },
    {
      "certificate_hash": "sha256:f48e00187f1fab134843cb171dce8cc205cf8054dc6d7adc50391124089545bb",
      "challenge_id": "ac-09122",
      "length": 307,
      "ok": true,
      "work": 5162
    },
    {
      "certificate_hash": "sha256:63ca97be0196187a3158aa2a79b02f378411c15bd18e2251e9fe1fb407ec735d",
      "challenge_id": "ac-01847",
      "length": 308,
      "ok": true,
      "work": 4625
    },
    {
      "certificate_hash": "sha256:7b1339128c7a77f8bdd7014f66707c157312b4815b756616d94e9c411bc58d6c",
      "challenge_id": "ac-08174",
      "length": 308,
      "ok": true,
      "work": 4697
    },
    {
      "certificate_hash": "sha256:0b8d3b3a7f9f76d58d38b5b70be3c8a6a16f566f75b34f3361299f3da84bf1c4",
      "challenge_id": "ac-07251",
      "length": 309,
      "ok": true,
      "work": 4866
    },
    {
      "certificate_hash": "sha256:60877d3f3d7ba16483b4a9979950b122e17c3686d69db14ea7e67eaef91fc2f6",
      "challenge_id": "ac-00083",
      "length": 310,
      "ok": true,
      "work": 4940
    },
    {
      "certificate_hash": "sha256:f43909e961421bc3a74130794cc343bbdaf2c24265f78e059e94d24d23e017cb",
      "challenge_id": "ac-09177",
      "length": 311,
      "ok": true,
      "work": 5181
    },
    {
      "certificate_hash": "sha256:77e11611cf1af5d82c42ce05857f9ee1a547981797992595ae1d6d9f55349d30",
      "challenge_id": "ac-03419",
      "length": 312,
      "ok": true,
      "work": 6309
    },
    {
      "certificate_hash": "sha256:285b475cb7c614636270998f085563fc1c685a2cbd25c2d8eecb2ae362611098",
      "challenge_id": "ac-07476",
      "length": 312,
      "ok": true,
      "work": 4784
    },
    {
      "certificate_hash": "sha256:00d2110c0aaa2902d2bf8be7ec347df65d51b78c0cfbc8413792b029a9710188",
      "challenge_id": "ac-09973",
      "length": 312,
      "ok": true,
      "work": 4562
    },
    {
      "certificate_hash": "sha256:67943b796c4b50c7e7d8302f427f078e04ca7ac70de2793936d5600ae6395ff0",
      "challenge_id": "ac-02945",
      "length": 316,
      "ok": true,
      "work": 5136
    },
    {
      "certificate_hash": "sha256:3c96f95f69d97efcfc4aa01322fb193eee339698ac682b417c4c58b67fecbbe4",
      "challenge_id": "ac-01570",
      "length": 317,
      "ok": true,
      "work": 4756
    },
    {
      "certificate_hash": "sha256:0cda920754c733cbf2c2a49ed2a4deb43a9084b0c2f0a2bc610830c64e225eee",
      "challenge_id": "ac-00003",
      "length": 319,
      "ok": true,
      "work": 5551
    },
    {
      "certificate_hash": "sha256:dc4cd2e30430dd0974289cbccb9eef0789d9be6c9b5fb4ba583e5bced85b1af0",
      "challenge_id": "ac-08756",
      "length": 319,
      "ok": true,
      "work": 4467
    },
    {
      "certificate_hash": "sha256:39131ea8bd996f53750a4dcc7bab511f1f7aa20cfab39baf72b1c52ea038eedd",
      "challenge_id": "ac-07269",
      "length": 321,
      "ok": true,
      "work": 4731
    },
    {
      "certificate_hash": "sha256:95392dc38ed31be69e1e5893e3f8672a709a9274c1ce24f4a84276d9d6b83b6e",
      "challenge_id": "ac-01722",
      "length": 324,
      "ok": true,
      "work": 5340
    },
    {
      "certificate_hash": "sha256:8aeee9a7207347d4461a22c341d126748d4fb157eddcfd209b80c3ba638dfd79",
      "challenge_id": "ac-04651",
      "length": 324,
      "ok": true,
      "work": 4979
    },
    {
      "certificate_hash": "sha256:2e33266129eeda723f3f3be5d593264fc454272a06d5fcef69704bc2fbc2326a",
      "challenge_id": "ac-04696",
      "length": 324,
      "ok": true,
      "work": 5382
    },
    {
      "certificate_hash": "sha256:65230af7759f1b8d161240cc57010126bc0aa321dc4a10970065d1aebb1ee936",
      "challenge_id": "ac-01674",
      "length": 326,
      "ok": true,
      "work": 6082
    },
    {
      "certificate_hash": "sha256:7a2a24f6012441c28615be8d071892b1cd5344f907ab036668c9bc8ed3ca5821",
      "challenge_id": "ac-00919",
      "length": 329,
      "ok": true,
      "work": 5191
    },
    {
      "certificate_hash": "sha256:ba0d79be0ca8e2559af3770119483457088a1f0d3878e8909c0eb55a24471809",
      "challenge_id": "ac-09357",
      "length": 329,
      "ok": true,
      "work": 5148
    },
    {
      "certificate_hash": "sha256:5c5c3dfb59dd1c8d5a9224c270c84f57ae46ad1b51712c8bc3609868b2dab24f",
      "challenge_id": "ac-09463",
      "length": 329,
      "ok": true,
      "work": 4899
    },
    {
      "certificate_hash": "sha256:aea3463000cbdcdfca55fbae3e93bebe8a00ebca8791781dbb0562aa1a257359",
      "challenge_id": "ac-03254",
      "length": 331,
      "ok": true,
      "work": 4979
    },
    {
      "certificate_hash": "sha256:190096a563013fee077d35b201fbc0044d3af16bfa6dce2488a13a7995d2c855",
      "challenge_id": "ac-08512",
      "length": 331,
      "ok": true,
      "work": 5063
    },
    {
      "certificate_hash": "sha256:c99e0c708ddb7e4a33b08e42eecdc161f03918bdf266d40fbcbd20b4d3388d1f",
      "challenge_id": "ac-09203",
      "length": 332,
      "ok": true,
      "work": 5174
    },
    {
      "certificate_hash": "sha256:4f584888688a72af5da02c7ecea85b0b5dcb4d4857f79b01312fa42a2319849c",
      "challenge_id": "ac-08363",
      "length": 335,
      "ok": true,
      "work": 5712
    },
    {
      "certificate_hash": "sha256:d81f8897c13350883d99a4ca62972800c418f9305750a09f74dae6335913d8fd",
      "challenge_id": "ac-04277",
      "length": 336,
      "ok": true,
      "work": 5568
    },
    {
      "certificate_hash": "sha256:95def9feb941c15c90d4936576d2eab08e6a009fc841dcddb7c1d8309fc2409a",
      "challenge_id": "ac-04769",
      "length": 336,
      "ok": true,
      "work": 5211
    },
    {
      "certificate_hash": "sha256:172080910b9a7cd3b998741f466fac0593bffce1d7555fa3b0826d29415c128f",
      "challenge_id": "ac-03061",
      "length": 337,
      "ok": true,
      "work": 5202
    },
    {
      "certificate_hash": "sha256:28bdc953f94a95d9dc9e092b67e61e188eb7853674c885d305e1a39030000c5e",
      "challenge_id": "ac-03857",
      "length": 337,
      "ok": true,
      "work": 5335
    },
    {
      "certificate_hash": "sha256:eb2963be3f2dd4f2c0d1d2942c68a0a45d22f38ec97d30d58fc712c745a85665",
      "challenge_id": "ac-00154",
      "length": 338,
      "ok": true,
      "work": 5867
    },
    {
      "certificate_hash": "sha256:3a1047f266aeb1eed60b8d8d00a291d629a791edbe3614c7fac75724e7d8963d",
      "challenge_id": "ac-03737",
      "length": 339,
      "ok": true,
      "work": 5589
    },
    {
      "certificate_hash": "sha256:8689fb5f103073d21c11f20978f7f88744ffaa1589a572aad453a825646153c1",
      "challenge_id": "ac-05014",
      "length": 341,
      "ok": true,
      "work": 5136
    },
    {
      "certificate_hash": "sha256:ffa9ede9419305c2ff89e9554407f5d11dce4ae2e3e6f9b6dc34cbd1ac3f84bb",
      "challenge_id": "ac-08634",
      "length": 341,
      "ok": true,
      "work": 7556
    },
    {
      "certificate_hash": "sha256:ce76de2b1c4461a946c819b64c657fcdd34b954952cd184f79e52d8f232235d4",
      "challenge_id": "ac-09438",
      "length": 341,
      "ok": true,
      "work": 6249
    },
    {
      "certificate_hash": "sha256:000819fb3e9ee17e0437c0c9e338421688ac370f60a1ff3a120e1b921701ca46",
      "challenge_id": "ac-09724",
      "length": 341,
      "ok": true,
      "work": 5609
    },
    {
      "certificate_hash": "sha256:75fe6a9b8b957df561fa6acc759ab59d2850bc684525f64a37f266cb9199e683",
      "challenge_id": "ac-05973",
      "length": 342,
      "ok": true,
      "work": 5091
    },
    {
      "certificate_hash": "sha256:2b6d7aefea60f18985517ba30ec701fc68bec3ef85a5f1b8555e66165e169298",
      "challenge_id": "ac-07738",
      "length": 342,
      "ok": true,
      "work": 5204
    },
    {
      "certificate_hash": "sha256:f61ebf459c213ee89c9c80605a21e53a1b793101454aee5b82cc4d75ebb35f0d",
      "challenge_id": "ac-07501",
      "length": 343,
      "ok": true,
      "work": 5485
    },
    {
      "certificate_hash": "sha256:b5b8b65b6448fb96dd4d807990c707ecaca3a7fcbe80bbe730f39173aeece969",
      "challenge_id": "ac-04353",
      "length": 344,
      "ok": true,
      "work": 5595
    },
    {
      "certificate_hash": "sha256:7c12f7d8c11b4fe709e8a6cff07dcba4b67887a16ecc9dd7f4042fe712a7a257",
      "challenge_id": "ac-03386",
      "length": 345,
      "ok": true,
      "work": 5120
    },
    {
      "certificate_hash": "sha256:1be4803c583d2ef21bd81bb23bf3b81db101ab5f04397d6d4776fdb9362c1171",
      "challenge_id": "ac-08601",
      "length": 345,
      "ok": true,
      "work": 5878
    },
    {
      "certificate_hash": "sha256:270aac102dd98f49323743d3f450b83ed8f18f764b5eab4fcce17ae69a1c7830",
      "challenge_id": "ac-03231",
      "length": 346,
      "ok": true,
      "work": 5735
    },
    {
      "certificate_hash": "sha256:7688fbbf4e236ff1e18340ea842897b4c441fae407200efb27bd5813c66d40af",
      "challenge_id": "ac-04915",
      "length": 346,
      "ok": true,
      "work": 5524
    },
    {
      "certificate_hash": "sha256:00ee6a0ff5b4c0d2387a0f9d9c6108e9b64944d8616714ccb01b323acc30f742",
      "challenge_id": "ac-05717",
      "length": 347,
      "ok": true,
      "work": 5545
    },
    {
      "certificate_hash": "sha256:c24fb9038ad628b046854c2d6488e0ca1863bae00e0de20c4790075cb5b580e7",
      "challenge_id": "ac-03167",
      "length": 348,
      "ok": true,
      "work": 5251
    },
    {
      "certificate_hash": "sha256:7896c490c19e76b2155212abd74807c668f4c729d9c88be625c747a05ffd9637",
      "challenge_id": "ac-00637",
      "length": 349,
      "ok": true,
      "work": 5580
    },
    {
      "certificate_hash": "sha256:a5f19b81d7bba7670f43c5d6386e61ef48da4238e3ed5c40ed0ba888b675fe4c",
      "challenge_id": "ac-05907",
      "length": 351,
      "ok": true,
      "work": 5815
    },
    {
      "certificate_hash": "sha256:ebaa158a020e06684ac33d88c4c2cb7084a143bdf0f5099314c3071822484d05",
      "challenge_id": "ac-06119",
      "length": 351,
      "ok": true,
      "work": 5159
    },
    {
      "certificate_hash": "sha256:f1af70c3945d5b7c17bd4e2c6b3e38a1e51f0b2aad0bb0aa827d45fdc8d434b2",
      "challenge_id": "ac-08197",
      "length": 351,
      "ok": true,
      "work": 5558
    },
    {
      "certificate_hash": "sha256:a90f4efb258520a5838661c8f3a8cc73bf38a3aff09efe2057cebaaaa14d1486",
      "challenge_id": "ac-01004",
      "length": 352,
      "ok": true,
      "work": 6125
    },
    {
      "certificate_hash": "sha256:3bdc28ff573baba124307b5a44bf39a4f400d02980b5cf89607a9a639f938f87",
      "challenge_id": "ac-05644",
      "length": 355,
      "ok": true,
      "work": 5868
    },
    {
      "certificate_hash": "sha256:9217a408b34d6d3d6d4230594f43982a21c4bc52fcabff123b773a3f6ef0d15f",
      "challenge_id": "ac-06034",
      "length": 355,
      "ok": true,
      "work": 5798
    },
    {
      "certificate_hash": "sha256:3fbf66a58ce114620c33eeeefccd49785745434fa183731b33237f11ddc553cd",
      "challenge_id": "ac-07749",
      "length": 355,
      "ok": true,
      "work": 5933
    },
    {
      "certificate_hash": "sha256:19b10190478812e0ac5a7065227e48c77a8f6ee99ac59ab47f44f4b5ce4546c5",
      "challenge_id": "ac-00170",
      "length": 356,
      "ok": true,
      "work": 5639
    },
    {
      "certificate_hash": "sha256:10ebb6d3aba2d2023bf370bca1a2c18b52e534e260d616f5a58809c35592f115",
      "challenge_id": "ac-00871",
      "length": 356,
      "ok": true,
      "work": 5935
    },
    {
      "certificate_hash": "sha256:25d0918637814e23632ee26b6341f7d6b992a42449dfa9a8251b9b63451bb1be",
      "challenge_id": "ac-03970",
      "length": 356,
      "ok": true,
      "work": 5380
    },
    {
      "certificate_hash": "sha256:175b42736e35f2518c1fcf8c435ded9bee45d2501198aeeef3105f3ffee460b9",
      "challenge_id": "ac-04015",
      "length": 356,
      "ok": true,
      "work": 5921
    },
    {
      "certificate_hash": "sha256:25b3bfc33b2936b53b6897d5470bc09eb54d3dca694d4b1ca9013ccc6f5904cf",
      "challenge_id": "ac-09997",
      "length": 357,
      "ok": true,
      "work": 6019
    },
    {
      "certificate_hash": "sha256:058aba642250d5469dc03f7b6120eab608348a7352ad71f34d636732047ae87b",
      "challenge_id": "ac-08651",
      "length": 359,
      "ok": true,
      "work": 5378
    },
    {
      "certificate_hash": "sha256:879eb63a20673946e27e579c5d28a73c9bb889cc9d66431d21ae294efed59bae",
      "challenge_id": "ac-00683",
      "length": 360,
      "ok": true,
      "work": 5470
    },
    {
      "certificate_hash": "sha256:da61769b40e84cd2e49ba2fe411f38f1bd426fb55916a56b51863c2413c318e6",
      "challenge_id": "ac-08238",
      "length": 360,
      "ok": true,
      "work": 6373
    },
    {
      "certificate_hash": "sha256:d9448dabd3cf22ed2c320ae883779a7c2547cf260ffdc4f7b3832aebc62c0753",
      "challenge_id": "ac-06285",
      "length": 364,
      "ok": true,
      "work": 5634
    },
    {
      "certificate_hash": "sha256:0203fbca17b614e9455c230bf91f5fb841c959d8a98e7f11c91ab20a54bf22cb",
      "challenge_id": "ac-03227",
      "length": 365,
      "ok": true,
      "work": 6186
    },
    {
      "certificate_hash": "sha256:99e3ffa916b3e784837011a3f09b70193cbc810b67aa88a87e54d4eadf25bd08",
      "challenge_id": "ac-09441",
      "length": 366,
      "ok": true,
      "work": 6118
    },
    {
      "certificate_hash": "sha256:7fd2b918c4ea0d8a69e8b024f5bdcac3be19c153d939456eebd68d111b85f75b",
      "challenge_id": "ac-00370",
      "length": 367,
      "ok": true,
      "work": 6287
    },
    {
      "certificate_hash": "sha256:75ec9728f9fc2aa10127c4a0ca96a6d86f6b2660d84278fe7dd86820ef0349b1",
      "challenge_id": "ac-01713",
      "length": 367,
      "ok": true,
      "work": 6650
    },
    {
      "certificate_hash": "sha256:541658b270df965abf1e37c1fbe4719cbfa2e20fae5517fc2ff76dc1bea26d60",
      "challenge_id": "ac-02057",
      "length": 368,
      "ok": true,
      "work": 5670
    },
    {
      "certificate_hash": "sha256:fe24ccd557f8ac63104785d3d8d6290150323bcc21b1b96144a2269e250a04c2",
      "challenge_id": "ac-02446",
      "length": 368,
      "ok": true,
      "work": 6000
    },
    {
      "certificate_hash": "sha256:5b34e0df1e2074109c8cbc92c01538e25d516d68f451c8a31d1637bf8b9e6410",
      "challenge_id": "ac-05440",
      "length": 368,
      "ok": true,
      "work": 6513
    },
    {
      "certificate_hash": "sha256:6318853c27f473210cf75552ee85279860ba53263880f3adc61fe0a51a5a41ba",
      "challenge_id": "ac-03693",
      "length": 371,
      "ok": true,
      "work": 5710
    },
    {
      "certificate_hash": "sha256:10232ef6b6c6980d138aea589459b149889427598673b87dfc8ac6e53dc904ae",
      "challenge_id": "ac-05390",
      "length": 372,
      "ok": true,
      "work": 5996
    },
    {
      "certificate_hash": "sha256:de7caf06aaee7d7abe3369a64152dc6c9153856359d5ce07aa9fa2dae0807005",
      "challenge_id": "ac-05571",
      "length": 372,
      "ok": true,
      "work": 6511
    },
    {
      "certificate_hash": "sha256:788e92178ebf8a7fbac707a146e5b2a98fd748fb34f8e0d4fa2cd0a82ea68eb7",
      "challenge_id": "ac-06887",
      "length": 375,
      "ok": true,
      "work": 6335
    },
    {
      "certificate_hash": "sha256:6712f69b8732e68c6e8450e395e6f2bf27d88d0c94d2931c0b6e34060bdd85ab",
      "challenge_id": "ac-09190",
      "length": 376,
      "ok": true,
      "work": 6044
    },
    {
      "certificate_hash": "sha256:83de0a267b6241643a2b0120df8baa339ae1fe73ae3eadb4a9b0f2f317325309",
      "challenge_id": "ac-01673",
      "length": 378,
      "ok": true,
      "work": 6217
    },
    {
      "certificate_hash": "sha256:46ed80339bdc9d8efb368f4f16ceccbd3612b1581d33eef6378f4cd2b99de0d2",
      "challenge_id": "ac-08729",
      "length": 378,
      "ok": true,
      "work": 6330
    },
    {
      "certificate_hash": "sha256:664db1e03b34637a779c68c0997247c5868515779101dc3e1d8e50302e285ab2",
      "challenge_id": "ac-00760",
      "length": 379,
      "ok": true,
      "work": 5996
    },
    {
      "certificate_hash": "sha256:0db66f5513f7379b75c8fd3f57a90f034684881f106e02eb644fbbe4e524493a",
      "challenge_id": "ac-03884",
      "length": 382,
      "ok": true,
      "work": 5936
    },
    {
      "certificate_hash": "sha256:b62eb79fa07a9a36bf5f685efdf7956d2dc993e8f6f51f56ac35abb35c58394c",
      "challenge_id": "ac-01950",
      "length": 383,
      "ok": true,
      "work": 6367
    },
    {
      "certificate_hash": "sha256:77842e41008c87b5bf251f9fb291caf8dac53a1dc3678dea4a452fed74e79a76",
      "challenge_id": "ac-00270",
      "length": 384,
      "ok": true,
      "work": 5919
    },
    {
      "certificate_hash": "sha256:305f593630d9400a209b3473af508972ee80dd03436c760c06961bc3b9ec6caa",
      "challenge_id": "ac-01729",
      "length": 384,
      "ok": true,
      "work": 6060
    },
    {
      "certificate_hash": "sha256:cbd8b12fa1160cd1751245265f46949b61829f020a1f3c7c9d37906e24735cf0",
      "challenge_id": "ac-04120",
      "length": 385,
      "ok": true,
      "work": 6487
    },
    {
      "certificate_hash": "sha256:55cdec1d93316b2386573c0fb74e9ece1b58d91a4a94c50f66a56c63cfa35256",
      "challenge_id": "ac-00183",
      "length": 386,
      "ok": true,
      "work": 5893
    },
    {
      "certificate_hash": "sha256:bb5175d97dda9aa0f5e1bb3545b5725348592c081368ce249da1e46289f04bde",
      "challenge_id": "ac-05621",
      "length": 387,
      "ok": true,
      "work": 6589
    },
    {
      "certificate_hash": "sha256:de31b63e26c4e7d502853ec39e34732429a8e3ade9299eab46c4584e5dedef20",
      "challenge_id": "ac-03795",
      "length": 388,
      "ok": true,
      "work": 6520
    },
    {
      "certificate_hash": "sha256:c0d7fea753f2e32db12a57a45174bd75d5349724df27a9834a2772d5452cae96",
      "challenge_id": "ac-01180",
      "length": 389,
      "ok": true,
      "work": 6599
    },
    {
      "certificate_hash": "sha256:ee2679d6baa12dcea1cc84e33800d7be0ccb37e110614dd6a006d141b9b95c86",
      "challenge_id": "ac-01919",
      "length": 389,
      "ok": true,
      "work": 6571
    },
    {
      "certificate_hash": "sha256:383e273808072d3b0b753f19bf0f4f5b820137d6e49803ed8a3c448356403110",
      "challenge_id": "ac-04863",
      "length": 389,
      "ok": true,
      "work": 6444
    },
    {
      "certificate_hash": "sha256:6b765968d6a02cb01932ff61b22919cfd9afe3d515e8633dca402ef7aaf6c996",
      "challenge_id": "ac-06571",
      "length": 390,
      "ok": true,
      "work": 5952
    },
    {
      "certificate_hash": "sha256:dc6c0e39652b2c07d6460219e1fb3483218c4ec954b518823490e89a0573f787",
      "challenge_id": "ac-04305",
      "length": 391,
      "ok": true,
      "work": 6313
    },
    {
      "certificate_hash": "sha256:43819250f997b9c3d1092ba0cff5a438ae86b910c7a015a13a44748be6cec85e",
      "challenge_id": "ac-03712",
      "length": 392,
      "ok": true,
      "work": 6020
    },
    {
      "certificate_hash": "sha256:05564f85449a52dd9d6f863c5240522a8fb8571092617728dd17cd15061f00bc",
      "challenge_id": "ac-06456",
      "length": 392,
      "ok": true,
      "work": 6644
    },
    {
      "certificate_hash": "sha256:5651e5c71ecc81ef95a8ba96c0f30c4d84a1c65c7991a6fac21f3622b051d6e4",
      "challenge_id": "ac-06906",
      "length": 392,
      "ok": true,
      "work": 6206
    },
    {
      "certificate_hash": "sha256:a0f23d81a56a7aaf165976ebdf0d81fd343a540c6b51cdb51ca2dfc766db1d6c",
      "challenge_id": "ac-09248",
      "length": 392,
      "ok": true,
      "work": 6517
    },
    {
      "certificate_hash": "sha256:07214007ba190ed1e58a2d4b86d8ba5a574aecbc8c160b49581b4d31d879ad7e",
      "challenge_id": "ac-04122",
      "length": 393,
      "ok": true,
      "work": 7135
    },
    {
      "certificate_hash": "sha256:8844409cf5c1580cfaf5a38a1f9d642a8e27e1f634763b7200d498a1f58e41c5",
      "challenge_id": "ac-05586",
      "length": 393,
      "ok": true,
      "work": 6540
    },
    {
      "certificate_hash": "sha256:690f9b078a784c8d27d134a41e32d55e4dfc61f9eec461a8c7ec8ee5a16b3a1a",
      "challenge_id": "ac-07558",
      "length": 393,
      "ok": true,
      "work": 7166
    },
    {
      "certificate_hash": "sha256:be50fef54e11ed0959107433df968cc0a42524821931dd89530e74b309943647",
      "challenge_id": "ac-02962",
      "length": 394,
      "ok": true,
      "work": 6194
    },
    {
      "certificate_hash": "sha256:2d64c0832a1ae806b45ef0e5ae14815b656d5b8c8fe388896f8e07daa2df275b",
      "challenge_id": "ac-04960",
      "length": 395,
      "ok": true,
      "work": 6475
    },
    {
      "certificate_hash": "sha256:aad39a717ced398f250ef5b1a7fc74ebf64d4f386548ea4e3c48e5698907dea1",
      "challenge_id": "ac-00400",
      "length": 396,
      "ok": true,
      "work": 6532
    },
    {
      "certificate_hash": "sha256:624084f6772a9c9ee2c48127d38066c85f71a7d2bdc365607931b08209adff8a",
      "challenge_id": "ac-09372",
      "length": 397,
      "ok": true,
      "work": 6747
    },
    {
      "certificate_hash": "sha256:0581f3637276bb86aa1c2c7b8e3e7ac84e0f23b8e83dba849a54952d56de4eb8",
      "challenge_id": "ac-01372",
      "length": 401,
      "ok": true,
      "work": 6630
    },
    {
      "certificate_hash": "sha256:07466a1fa53327ab21551dedaaa07f731abc15d4321b6379458ba3370df96523",
      "challenge_id": "ac-01331",
      "length": 402,
      "ok": true,
      "work": 6893
    },
    {
      "certificate_hash": "sha256:0ea545d899954e2f849a61f656f1559bc307c9920df08bcbb34e0e60c135b3da",
      "challenge_id": "ac-09608",
      "length": 402,
      "ok": true,
      "work": 6131
    },
    {
      "certificate_hash": "sha256:58a4990f403a48161970a6bb9e5876c9383ea801eec1410279293998f02ea36e",
      "challenge_id": "ac-08958",
      "length": 408,
      "ok": true,
      "work": 6479
    },
    {
      "certificate_hash": "sha256:f97a52b34ae32f5003cf515d3ab2748e019e2f0f3ddfdfdfdfe01dd5007b5731",
      "challenge_id": "ac-01250",
      "length": 409,
      "ok": true,
      "work": 6817
    },
    {
      "certificate_hash": "sha256:8cf55376c1fd096e5eaa5cf0ed642faecbe2a1c2e973a90ac27a3af86e75f97b",
      "challenge_id": "ac-07120",
      "length": 411,
      "ok": true,
      "work": 6846
    },
    {
      "certificate_hash": "sha256:6636d6afe1087a05ba2a16bce49a4f00a0782b3cb33e0f8d4383190929cc6ac4",
      "challenge_id": "ac-06188",
      "length": 412,
      "ok": true,
      "work": 6716
    },
    {
      "certificate_hash": "sha256:0b0ea5cbddf2959dcf186930dfb9df490bf1b441b47b5b81bc311c047d5390ea",
      "challenge_id": "ac-06763",
      "length": 412,
      "ok": true,
      "work": 6498
    },
    {
      "certificate_hash": "sha256:c31eb01891d1cb75872f7d28ff0d492a92fb3b32145251c063b7828bc59f79c7",
      "challenge_id": "ac-07892",
      "length": 412,
      "ok": true,
      "work": 6863
    },
    {
      "certificate_hash": "sha256:1f97f4d7836a17717f9c71976088edacddcf30dd2a3e4938bb76f5d2f1775d1f",
      "challenge_id": "ac-09929",
      "length": 412,
      "ok": true,
      "work": 6220
    },
    {
      "certificate_hash": "sha256:37d042315054bdc3f421daeb64df5f6145d962efe6c3997f3069c56d82cbe20c",
      "challenge_id": "ac-00757",
      "length": 413,
      "ok": true,
      "work": 7489
    },
    {
      "certificate_hash": "sha256:4c2377e474333fc1cf061a8aaeb09e7dc1eec9967a7bf8868ebe57443134cd15",
      "challenge_id": "ac-03134",
      "length": 413,
      "ok": true,
      "work": 6895
    },
    {
      "certificate_hash": "sha256:23eb0e478ad3560be345eba530576ae185c9061f6cc13ea17b523d290da247fb",
      "challenge_id": "ac-05088",
      "length": 414,
      "ok": true,
      "work": 6860
    },
    {
      "certificate_hash": "sha256:02e45a6c450577a1711b2b51a76fd059e15efd2d5778d851bc66abbb3592b784",
      "challenge_id": "ac-08616",
      "length": 414,
      "ok": true,
      "work": 7115
    },
    {
      "certificate_hash": "sha256:66e4605a00adf51806eab917ea7e31b8223bf960113194b1f3ea8175978101c5",
      "challenge_id": "ac-00047",
      "length": 416,
      "ok": true,
      "work": 6604
    },
    {
      "certificate_hash": "sha256:90c86e5ae3f6db1ca75b676d353d4029dccbc10e6f38247bda82f04efba77e33",
      "challenge_id": "ac-02289",
      "length": 416,
      "ok": true,
      "work": 7154
    },
    {
      "certificate_hash": "sha256:e7d1e8315d35dab48fbc6b7de5eb365b55583a9240f56ee34f68f9a69aebb8db",
      "challenge_id": "ac-05656",
      "length": 416,
      "ok": true,
      "work": 8595
    },
    {
      "certificate_hash": "sha256:644726df5e7068cbd160bd36aa0910edfdc9fb9ecac9cb2b16c4885d87aeed8d",
      "challenge_id": "ac-06055",
      "length": 416,
      "ok": true,
      "work": 6928
    },
    {
      "certificate_hash": "sha256:582ff9c0ddeb4d46ab7bbfcfd2844d8952cd52f864b38964082f1d388381c7c4",
      "challenge_id": "ac-06919",
      "length": 416,
      "ok": true,
      "work": 6408
    },
    {
      "certificate_hash": "sha256:1abb7ecc80249131cf21b18c345b0581ef48839e07ef7272f87e9fb40c9c76f6",
      "challenge_id": "ac-09432",
      "length": 416,
      "ok": true,
      "work": 6942
    },
    {
      "certificate_hash": "sha256:508fb27d549ec2a4d30febc923933c9094f34bea60f299e1122e5bba55571e09",
      "challenge_id": "ac-04151",
      "length": 417,
      "ok": true,
      "work": 7088
    },
    {
      "certificate_hash": "sha256:8cd705b40afd9b860a2205331442a21ece6dc4c3bd81cdc8a382133931bc9532",
      "challenge_id": "ac-08832",
      "length": 417,
      "ok": true,
      "work": 6943
    },
    {
      "certificate_hash": "sha256:3c6d2ef7ac4cc982ac7fce6b4dff1c5eb508dd17361b160d9ec03f27d8c00ade",
      "challenge_id": "ac-09570",
      "length": 417,
      "ok": true,
      "work": 6527
    },
    {
      "certificate_hash": "sha256:be0645e8b670519785b1de891fff18ce1b189e6cb37e2b81ffe7efb0018730aa",
      "challenge_id": "ac-01656",
      "length": 421,
      "ok": true,
      "work": 7173
    },
    {
      "certificate_hash": "sha256:4f89ce33d779b481a996baba789c7c4b6cf9a8c0e2ff81be0f52b0aae15ad501",
      "challenge_id": "ac-02105",
      "length": 421,
      "ok": true,
      "work": 7056
    },
    {
      "certificate_hash": "sha256:e9199796cad78ed18a0de373bc8b11ae427222d63ab0e280eab003f2c4528a79",
      "challenge_id": "ac-04459",
      "length": 421,
      "ok": true,
      "work": 6828
    },
    {
      "certificate_hash": "sha256:dac4e7836838d6bb63af828d2d1925ec264bbb2d6f7bc3cfc550073dd96fabf3",
      "challenge_id": "ac-08077",
      "length": 421,
      "ok": true,
      "work": 7980
    },
    {
      "certificate_hash": "sha256:d59b7777297fb007e5d51a61e486e4b078dc16caaa3f093e57accd698d79529b",
      "challenge_id": "ac-03095",
      "length": 423,
      "ok": true,
      "work": 7108
    },
    {
      "certificate_hash": "sha256:506da007d0b9093bfd830f155f4793cb4d350166c8b776d2d963914f4e182ce9",
      "challenge_id": "ac-02345",
      "length": 424,
      "ok": true,
      "work": 6395
    },
    {
      "certificate_hash": "sha256:a2a3c5dc377cba4a5fbf5f1d36d15f06302c5b049b64cc14b0012ef2e9246f89",
      "challenge_id": "ac-04821",
      "length": 424,
      "ok": true,
      "work": 7173
    },
    {
      "certificate_hash": "sha256:fb4c22d8792f711c449b95c97a0d152d501ba6d13b5a8b80234b5a5bfe1c93a2",
      "challenge_id": "ac-04879",
      "length": 425,
      "ok": true,
      "work": 7214
    },
    {
      "certificate_hash": "sha256:58bfa86a8a2f550092d94d9cb860fb3d5941b8e3a41bb12e2c646b2e6ade7b25",
      "challenge_id": "ac-06652",
      "length": 425,
      "ok": true,
      "work": 6670
    },
    {
      "certificate_hash": "sha256:64ccddd02be95d873f99d6573b4e9c77c940a987b9588d06d440de213cfa0cd1",
      "challenge_id": "ac-09618",
      "length": 425,
      "ok": true,
      "work": 6914
    },
    {
      "certificate_hash": "sha256:303252826cb8ff85223f92c4134552801ce259c7937059358111ebe73ba1594b",
      "challenge_id": "ac-04906",
      "length": 426,
      "ok": true,
      "work": 6323
    },
    {
      "certificate_hash": "sha256:ad49d9f0c468be2c3469caaa03239f6c25036db590cbd05fb2ac0f1fc4b0d2f1",
      "challenge_id": "ac-03250",
      "length": 427,
      "ok": true,
      "work": 7292
    },
    {
      "certificate_hash": "sha256:4eb2c73b67cfafce9abcdde8c5506cec893f411182a821736b8aacd76b614c9f",
      "challenge_id": "ac-04628",
      "length": 427,
      "ok": true,
      "work": 6279
    },
    {
      "certificate_hash": "sha256:6d13551f8879dae09a2e32767053bc27061478e1e240ecb523b35d081b03cb2c",
      "challenge_id": "ac-02802",
      "length": 428,
      "ok": true,
      "work": 7180
    },
    {
      "certificate_hash": "sha256:291365b243845f7f7b97992a86f5c59b5c71df944f0c6c39b3d9a43f54033fa6",
      "challenge_id": "ac-00664",
      "length": 429,
      "ok": true,
      "work": 6278
    },
    {
      "certificate_hash": "sha256:08b050f7c296ed28e6def2190c85eb89e426c0db390ed71855251ee02bec0111",
      "challenge_id": "ac-01564",
      "length": 429,
      "ok": true,
      "work": 7952
    },
    {
      "certificate_hash": "sha256:015554f2323d919f597a302153e43e81ddf8d7cdeea3cfc671c4f6c1a34d6476",
      "challenge_id": "ac-01971",
      "length": 429,
      "ok": true,
      "work": 6960
    },
    {
      "certificate_hash": "sha256:acfbe0aa49450f5fed9b1964b01e254889023243addbeeb039b30974cf3167e2",
      "challenge_id": "ac-07317",
      "length": 429,
      "ok": true,
      "work": 6980
    },
    {
      "certificate_hash": "sha256:9c74958d9fd491847e695aee7e39a8f1a0cb4f5aa57aa84932ded01f5250e38d",
      "challenge_id": "ac-06828",
      "length": 430,
      "ok": true,
      "work": 7151
    },
    {
      "certificate_hash": "sha256:977fe89029c9a7590b27420d82b050b26dbb1a76513bf8bf2b596772ebc38dad",
      "challenge_id": "ac-08275",
      "length": 430,
      "ok": true,
      "work": 6682
    },
    {
      "certificate_hash": "sha256:29314f2336b99f9460046df7a16136ead5b59c30a5fd3b7464025f9c52e7889c",
      "challenge_id": "ac-00648",
      "length": 431,
      "ok": true,
      "work": 6765
    },
    {
      "certificate_hash": "sha256:fd77f71588e23400deaf5e5a5617cf39ee7e8d5892b3c79ab3911da05472c15f",
      "challenge_id": "ac-05264",
      "length": 431,
      "ok": true,
      "work": 7261
    },
    {
      "certificate_hash": "sha256:586c5df67faa29173bc3abfe8d00721888b93eb025f06baeee642afe2b81ae3a",
      "challenge_id": "ac-03188",
      "length": 433,
      "ok": true,
      "work": 7285
    },
    {
      "certificate_hash": "sha256:ca98a8d4fd8f527cc46d235ceffa4e87af596815d5fb046246be5fbc14481160",
      "challenge_id": "ac-07995",
      "length": 433,
      "ok": true,
      "work": 7278
    },
    {
      "certificate_hash": "sha256:bcab03089ead8107302622d4ba7d9db8c49e7c9b87f0869d3f7804708395398c",
      "challenge_id": "ac-02472",
      "length": 434,
      "ok": true,
      "work": 7072
    },
    {
      "certificate_hash": "sha256:b6043b06eaa08d1c4a5b27eb8d1d9efe3a95bb3db72b7856f1acb2f425c23c47",
      "challenge_id": "ac-01232",
      "length": 435,
      "ok": true,
      "work": 7998
    },
    {
      "certificate_hash": "sha256:0d0ae924153a68cc0da355b38cb86fddd11a776e6e283341bf8a9c9ee0097ab4",
      "challenge_id": "ac-08088",
      "length": 435,
      "ok": true,
      "work": 7294
    },
    {
      "certificate_hash": "sha256:9ca03335efc6322e8677b6c8d3735c27d333bb07ddc136190c961df605a20642",
      "challenge_id": "ac-02352",
      "length": 437,
      "ok": true,
      "work": 7456
    },
    {
      "certificate_hash": "sha256:34eb0fde0b910720a4dd6c7419f0328efc48953c0bc62cc3fa09e1cea97f18bd",
      "challenge_id": "ac-06051",
      "length": 439,
      "ok": true,
      "work": 7556
    },
    {
      "certificate_hash": "sha256:0af29af483ab42307234ffc706f33fbdf893af1ec387454e36033dba9432939b",
      "challenge_id": "ac-10020",
      "length": 439,
      "ok": true,
      "work": 6935
    },
    {
      "certificate_hash": "sha256:adb7fdc557a89652dfd67204c0797cbb5b4b70a349ad380fbbe5b12ee0f1905e",
      "challenge_id": "ac-00460",
      "length": 442,
      "ok": true,
      "work": 7434
    },
    {
      "certificate_hash": "sha256:91e66d4cb8329693804a10dd317672d722fc0c4d50a62ded31d1e844fe63100e",
      "challenge_id": "ac-05395",
      "length": 443,
      "ok": true,
      "work": 6998
    },
    {
      "certificate_hash": "sha256:028fa97c8452a877be310c2579389ad5bba2ed3ba3f05850e6a9a98b958f7c1c",
      "challenge_id": "ac-09375",
      "length": 443,
      "ok": true,
      "work": 7047
    },
    {
      "certificate_hash": "sha256:6f62c7fe477c02762b12a29b2165dfc984e14100b83b52f9997a5c24a4bfd1b6",
      "challenge_id": "ac-00740",
      "length": 444,
      "ok": true,
      "work": 7528
    },
    {
      "certificate_hash": "sha256:4f58ce9f002a9d05b256d93beababb5468b6b4b034d3f95a5aef54b75d5f2d48",
      "challenge_id": "ac-02394",
      "length": 445,
      "ok": true,
      "work": 6535
    },
    {
      "certificate_hash": "sha256:e2feb96cd5900e9f04289b434eca0fa70ed1ba1ee325490b03c4dd1256ea7ac8",
      "challenge_id": "ac-02656",
      "length": 447,
      "ok": true,
      "work": 7548
    },
    {
      "certificate_hash": "sha256:a87e6906fc69b73bd8cdedacd83f445fb42f3abd7ec0768e8d28ea2f9f1ac96c",
      "challenge_id": "ac-04040",
      "length": 447,
      "ok": true,
      "work": 7814
    },
    {
      "certificate_hash": "sha256:177cf2659a2080964b248587aec8c13c588533844804088895ea12125974d23d",
      "challenge_id": "ac-07215",
      "length": 448,
      "ok": true,
      "work": 7021
    },
    {
      "certificate_hash": "sha256:919b7d0344c0530fe6babc86b62ac4564482b2ae275bc81b854d37d705559e43",
      "challenge_id": "ac-08674",
      "length": 448,
      "ok": true,
      "work": 7223
    },
    {
      "certificate_hash": "sha256:f41f42975fd3d2269b61f9613874da5024a545f25d088dccfc5793a124c378db",
      "challenge_id": "ac-04546",
      "length": 449,
      "ok": true,
      "work": 7817
    },
    {
      "certificate_hash": "sha256:012578eb59c299d7aa050a85b5a162173f50d8db54665ca6b1b63c02b4480595",
      "challenge_id": "ac-07875",
      "length": 451,
      "ok": true,
      "work": 7286
    },
    {
      "certificate_hash": "sha256:615b77e57b3224c9f3df0ed6530c0cf3ef038e842364f3f9bb55e16efde82fa1",
      "challenge_id": "ac-08011",
      "length": 452,
      "ok": true,
      "work": 7683
    },
    {
      "certificate_hash": "sha256:2eb649017a712e0b68a68069edc0553aced5735dfe141d9a48bc9a03889e635e",
      "challenge_id": "ac-04199",
      "length": 454,
      "ok": true,
      "work": 7414
    },
    {
      "certificate_hash": "sha256:832fefd8d63fefe88aa00ad18893acee88a7ea29f75c33064cbd1ea4286f461b",
      "challenge_id": "ac-09200",
      "length": 454,
      "ok": true,
      "work": 7616
    },
    {
      "certificate_hash": "sha256:4e8c9025fc77869d5f33b8473e00f87ff483f035c4538c5515cd6c074e612149",
      "challenge_id": "ac-00513",
      "length": 456,
      "ok": true,
      "work": 6830
    },
    {
      "certificate_hash": "sha256:4d607086d0d7599303cf3ecfb0b12939f8d25c530e003a6b0b0fa5514738eb60",
      "challenge_id": "ac-02904",
      "length": 456,
      "ok": true,
      "work": 6864
    },
    {
      "certificate_hash": "sha256:94fa7f187aebfec7d4e1910b21cafb3d54166a55ceac6f6d8f15e4eff30e8da8",
      "challenge_id": "ac-07387",
      "length": 457,
      "ok": true,
      "work": 7729
    },
    {
      "certificate_hash": "sha256:8695ec645f492f18d6654d9e360518165bba709cfb18de59b82ea85fe25ccad1",
      "challenge_id": "ac-07463",
      "length": 458,
      "ok": true,
      "work": 7670
    },
    {
      "certificate_hash": "sha256:d48710e7cffa3baeffb0d95b9f7db008d4ed6879055ee5e6f49ab450ee2b9cba",
      "challenge_id": "ac-02235",
      "length": 459,
      "ok": true,
      "work": 8075
    },
    {
      "certificate_hash": "sha256:fb0c3aa3325da4a881f563cd34f854d91f49f1c50566ad03ab26b7038c67bc99",
      "challenge_id": "ac-08310",
      "length": 459,
      "ok": true,
      "work": 7715
    },
    {
      "certificate_hash": "sha256:d069a1c306b8cdfe7f1da348ce73bd9e46c37a652016dcb56fe25393d93b5f16",
      "challenge_id": "ac-00261",
      "length": 460,
      "ok": true,
      "work": 6905
    },
    {
      "certificate_hash": "sha256:625da7f9ea30c60c6eb8c2f868bf54dfdafef5206832b1bd71cca9190033f435",
      "challenge_id": "ac-00552",
      "length": 460,
      "ok": true,
      "work": 7722
    },
    {
      "certificate_hash": "sha256:45af652445f5588e8e9138e676eac838f96287f1ebba30d30075a2735c879021",
      "challenge_id": "ac-05891",
      "length": 460,
      "ok": true,
      "work": 8874
    },
    {
      "certificate_hash": "sha256:766842b73b7b1a79e38bcd13d450035ca6d9d7e1afcc70497d9c89eaa69d80b0",
      "challenge_id": "ac-09316",
      "length": 460,
      "ok": true,
      "work": 7744
    },
    {
      "certificate_hash": "sha256:59def4ecbf6e29ab8e80d7bef08b0c4edea8527506be51908f888f70c01914cb",
      "challenge_id": "ac-02694",
      "length": 461,
      "ok": true,
      "work": 7788
    },
    {
      "certificate_hash": "sha256:3b022a7f02279f86ef5a3cba7a89b14fcf292608732327dc458ef3f6cecca08f",
      "challenge_id": "ac-08655",
      "length": 461,
      "ok": true,
      "work": 9335
    },
    {
      "certificate_hash": "sha256:d2bd2a494af34afeda7ba548a73bb196995890d01a8c5dcf87cdf985d33ff237",
      "challenge_id": "ac-04896",
      "length": 462,
      "ok": true,
      "work": 7315
    },
    {
      "certificate_hash": "sha256:23719ebd555980930b8909214f7da8955914734982804fce21befd3b28ef5dd9",
      "challenge_id": "ac-08301",
      "length": 463,
      "ok": true,
      "work": 8129
    },
    {
      "certificate_hash": "sha256:8136c44ad5238af8d93ac6a991f6be337f6db5ec0a4f9247690b3350650c6578",
      "challenge_id": "ac-03457",
      "length": 464,
      "ok": true,
      "work": 7933
    },
    {
      "certificate_hash": "sha256:f947a72c96a4238058733a21e93cd496824ddec3859b7c40b6236a4656a4a121",
      "challenge_id": "ac-01652",
      "length": 465,
      "ok": true,
      "work": 7342
    },
    {
      "certificate_hash": "sha256:f7ca9e3161fd43e6a4fa5350fcf959b73ae5355b8f9e56f44d3c11a7cc1bfc1b",
      "challenge_id": "ac-03388",
      "length": 465,
      "ok": true,
      "work": 7239
    },
    {
      "certificate_hash": "sha256:f1ad117363ec221e0791a4b2e06a5155cad23e9210dc49db0351110dbeb2d05a",
      "challenge_id": "ac-07045",
      "length": 465,
      "ok": true,
      "work": 8003
    },
    {
      "certificate_hash": "sha256:2195eba26a649362991396ff4ee8cc1c3c1298537968b8f892e72b52b0638b0a",
      "challenge_id": "ac-08581",
      "length": 465,
      "ok": true,
      "work": 6982
    },
    {
      "certificate_hash": "sha256:ff944b6374f396f6c065c58f645f37012f926493024e2df1cbdc70e362468416",
      "challenge_id": "ac-05246",
      "length": 466,
      "ok": true,
      "work": 7938
    },
    {
      "certificate_hash": "sha256:1618f15591cd74c5ee9f2544682ff3ba6e19f0622a3df40b301e0fee0ca32a88",
      "challenge_id": "ac-05257",
      "length": 466,
      "ok": true,
      "work": 8118
    },
    {
      "certificate_hash": "sha256:202145293766cca24ba7deba4ab784a8dde831fa4c94e46acbebf4805cb71f35",
      "challenge_id": "ac-03780",
      "length": 467,
      "ok": true,
      "work": 7825
    },
    {
      "certificate_hash": "sha256:847a240d7218035a12b55ad7d48c09ae9d7ad29f03eeb1ae512fb2f86fc23568",
      "challenge_id": "ac-03044",
      "length": 468,
      "ok": true,
      "work": 7911
    },
    {
      "certificate_hash": "sha256:3479bedf21de4ec58327f69a894b2acd0777af92c331c0f78d9df68ac4007565",
      "challenge_id": "ac-04875",
      "length": 469,
      "ok": true,
      "work": 7962
    },
    {
      "certificate_hash": "sha256:7830e29a7652865f423f3803e6f341b043ada93105b1889923dc09930fb37e99",
      "challenge_id": "ac-05573",
      "length": 469,
      "ok": true,
      "work": 9161
    },
    {
      "certificate_hash": "sha256:2b49ff3ee48666bc94d8a6860f5e98b52a14583054f78e9b5f7a40aa75868bd9",
      "challenge_id": "ac-05068",
      "length": 470,
      "ok": true,
      "work": 10187
    },
    {
      "certificate_hash": "sha256:6e022d32bcf0a3b83d0183b6887229fe539c277a238de28672dbb1e5b4fe21e4",
      "challenge_id": "ac-00511",
      "length": 471,
      "ok": true,
      "work": 7941
    },
    {
      "certificate_hash": "sha256:e6d3b866dfcb900f60cdaa079381729824b7ceb5328111b0bd95660b4b5b181e",
      "challenge_id": "ac-07899",
      "length": 473,
      "ok": true,
      "work": 7632
    },
    {
      "certificate_hash": "sha256:ca4e81d126e4dec0ceab72ff9d036dc2a267a9ed5594bd55bc45802394ea565d",
      "challenge_id": "ac-01929",
      "length": 475,
      "ok": true,
      "work": 8237
    },
    {
      "certificate_hash": "sha256:d391b7dadac46f13719d1c852586e3aee0fe27846efdaae4d0e1ee0f35b8ede4",
      "challenge_id": "ac-06213",
      "length": 476,
      "ok": true,
      "work": 8590
    },
    {
      "certificate_hash": "sha256:9f289e5bac952222b56844cac4a9d4013013497e7820d8d643e7f398043bfc0f",
      "challenge_id": "ac-07602",
      "length": 476,
      "ok": true,
      "work": 7844
    },
    {
      "certificate_hash": "sha256:ca2992425ff4473f560e4b514218ff5e08a81459bb10a087ea07cf5952f07acb",
      "challenge_id": "ac-07039",
      "length": 478,
      "ok": true,
      "work": 8274
    },
    {
      "certificate_hash": "sha256:ab115e9fe7f214dd34fece1ba2af3a54091645ec3fe44c99d8f9964bd20177b4",
      "challenge_id": "ac-04989",
      "length": 479,
      "ok": true,
      "work": 8322
    },
    {
      "certificate_hash": "sha256:aedaeb414fa8b56ea068b8211e587240e91fd9b996ff62f5c1dfef89c02dce71",
      "challenge_id": "ac-02845",
      "length": 480,
      "ok": true,
      "work": 8403
    },
    {
      "certificate_hash": "sha256:826a43c5fa8c39c62d83dca9c6a60062841348f363466aa7ca13911e18d20c74",
      "challenge_id": "ac-07783",
      "length": 480,
      "ok": true,
      "work": 8225
    },
    {
      "certificate_hash": "sha256:1ad6c03c3001a7ec2cd0a6128878e303b3da285484f82ccd4f2d05cddd2dd8a8",
      "challenge_id": "ac-10026",
      "length": 480,
      "ok": true,
      "work": 8137
    },
    {
      "certificate_hash": "sha256:7168f24eb8cd03c939db7c8b94427cd0755ce1c618a29d87796d6d4cb3d09e78",
      "challenge_id": "ac-06909",
      "length": 484,
      "ok": true,
      "work": 7482
    },
    {
      "certificate_hash": "sha256:122db72892f0a1f9f769847594b3a41694f3f8165dce1a6a1fcaeebe6bb34797",
      "challenge_id": "ac-08913",
      "length": 484,
      "ok": true,
      "work": 7703
    },
    {
      "certificate_hash": "sha256:06162b97b2d682b06c2d3eae658fc3cf2986a73941262e7acedad9e931d988f7",
      "challenge_id": "ac-02199",
      "length": 486,
      "ok": true,
      "work": 7802
    },
    {
      "certificate_hash": "sha256:eb07f118dba491374af85e8811fad39d91b8f4fbb341e1148158b6c59e5094ea",
      "challenge_id": "ac-06276",
      "length": 486,
      "ok": true,
      "work": 7879
    },
    {
      "certificate_hash": "sha256:e7195c68d4fca57ce8320dfec38b33831b63053c1bfc6acc64533f1c1441d885",
      "challenge_id": "ac-03992",
      "length": 490,
      "ok": true,
      "work": 8293
    },
    {
      "certificate_hash": "sha256:cb9657711964178a2d727a9d8af0f3573ad8086850ad3ac706d90baf8d24649b",
      "challenge_id": "ac-04448",
      "length": 490,
      "ok": true,
      "work": 8300
    },
    {
      "certificate_hash": "sha256:6fdb82cdc0b1d76fd9d2df78c7438c3fbf88fcc0385c4a284ce6040b990b9aa4",
      "challenge_id": "ac-01377",
      "length": 491,
      "ok": true,
      "work": 8265
    },
    {
      "certificate_hash": "sha256:a7c7f8e69ad3e8ba021b8d89d5762d29e88d4ce7e50b5fead3ec95da11564bf7",
      "challenge_id": "ac-06521",
      "length": 491,
      "ok": true,
      "work": 8335
    },
    {
      "certificate_hash": "sha256:1c6e29e58f523fc15602929fe4587c4ad7dcb8bb75eae6cabaa60c01a01cbc23",
      "challenge_id": "ac-03516",
      "length": 492,
      "ok": true,
      "work": 8365
    },
    {
      "certificate_hash": "sha256:6858035a7b5eeb281aa224cadd51abebdf74d5bc873cd1e510a79c3daa8147a0",
      "challenge_id": "ac-07238",
      "length": 492,
      "ok": true,
      "work": 8507
    },
    {
      "certificate_hash": "sha256:dcb78337eeff46ae34a086822227cf8960691c39a80443730f9a8838e7182dc9",
      "challenge_id": "ac-08008",
      "length": 492,
      "ok": true,
      "work": 8471
    },
    {
      "certificate_hash": "sha256:d40c0cf477eef6f5f206ffd832f479c3151f50ace3d2138488263e26c1ac4e65",
      "challenge_id": "ac-05779",
      "length": 493,
      "ok": true,
      "work": 8512
    },
    {
      "certificate_hash": "sha256:ad4874284f863617d4f4c168f750e31f2925193ac19fa2c1751d25c390eba843",
      "challenge_id": "ac-06186",
      "length": 493,
      "ok": true,
      "work": 7868
    },
    {
      "certificate_hash": "sha256:297a5cfc7d7aae8a460cea116ca5d14b262fde5af7a059ffe4aa3efb3fed8487",
      "challenge_id": "ac-09646",
      "length": 494,
      "ok": true,
      "work": 7847
    },
    {
      "certificate_hash": "sha256:f0515d06deaadbd67069123eddb206dc95635a3bcad872f9f0753e956680ce2c",
      "challenge_id": "ac-01386",
      "length": 495,
      "ok": true,
      "work": 8648
    },
    {
      "certificate_hash": "sha256:46e1aeadbeb0d1fe91eb7794aeea7ddbfbe3b4aa9de59bdcd61392bb63f20f49",
      "challenge_id": "ac-07913",
      "length": 495,
      "ok": true,
      "work": 8658
    },
    {
      "certificate_hash": "sha256:34f30c54150c63e16e0e52e282235cf1fcfe802a3c0536a6cc3c6b05efdc664f",
      "challenge_id": "ac-02308",
      "length": 496,
      "ok": true,
      "work": 8584
    },
    {
      "certificate_hash": "sha256:7825abc068df58f3943d8a6c1e675f6e2f9f2f26aa902b53767fbab2932b5520",
      "challenge_id": "ac-02818",
      "length": 496,
      "ok": true,
      "work": 7851
    },
    {
      "certificate_hash": "sha256:f117769eda46047889daf4c89f803657c7ef29c37f4967a64e4d26d3e6beb707",
      "challenge_id": "ac-09422",
      "length": 496,
      "ok": true,
      "work": 7963
    },
    {
      "certificate_hash": "sha256:d312255bfef57dd250040d7af04959a48e0e8b069a1f86d391331c19468827b7",
      "challenge_id": "ac-05458",
      "length": 498,
      "ok": true,
      "work": 7984
    },
    {
      "certificate_hash": "sha256:511edac9783cacee372115faa775c1d571f7fd82d37e13938b1ce58df1f17a8b",
      "challenge_id": "ac-09808",
      "length": 498,
      "ok": true,
      "work": 8685
    },
    {
      "certificate_hash": "sha256:18c1148649e49a241b59b139e194b4a98ba5e1a63f9947e5471be30691518e70",
      "challenge_id": "ac-04939",
      "length": 500,
      "ok": true,
      "work": 8001
    },
    {
      "certificate_hash": "sha256:441361e5ad2ea9dc313471bd99002b3ab45ef61b7d650fe24adef008b431ff5a",
      "challenge_id": "ac-00787",
      "length": 501,
      "ok": true,
      "work": 8072
    },
    {
      "certificate_hash": "sha256:a41f4e401497348966c1815a77f108c43efd28366eaf7f1b758c0065729d84e5",
      "challenge_id": "ac-08487",
      "length": 501,
      "ok": true,
      "work": 8740
    },
    {
      "certificate_hash": "sha256:9fe0ec3515fd27122e646684c6edb21a61234587c67f4a413b0a971037d06b91",
      "challenge_id": "ac-01202",
      "length": 504,
      "ok": true,
      "work": 8787
    },
    {
      "certificate_hash": "sha256:c01b2028f4393f048f9f3c7392f43a6117bbded57ff8c64cbd5af079b0a20eaf",
      "challenge_id": "ac-05469",
      "length": 505,
      "ok": true,
      "work": 7623
    },
    {
      "certificate_hash": "sha256:964d19b91d4582f23f0982b00d67dbc545a154b8a1665184b31c66eef0068133",
      "challenge_id": "ac-02375",
      "length": 506,
      "ok": true,
      "work": 8729
    },
    {
      "certificate_hash": "sha256:2a737aed1b88f273792a2e1a7761988d24c85e2822ea710b27aead6ea54c2d41",
      "challenge_id": "ac-03753",
      "length": 507,
      "ok": true,
      "work": 8524
    },
    {
      "certificate_hash": "sha256:15e839df8bc8dd13cb6750ed974d6b688448350d92be0cc43048256434738754",
      "challenge_id": "ac-04763",
      "length": 507,
      "ok": true,
      "work": 8182
    },
    {
      "certificate_hash": "sha256:a16034f030065169f5c6655cd50df45cbe06fb4325fc023ccb0a76f681cd7359",
      "challenge_id": "ac-05272",
      "length": 509,
      "ok": true,
      "work": 8178
    },
    {
      "certificate_hash": "sha256:c1d50942938c30ca97d818947de76de4d3051bca413200b6463ec89f45a22cdd",
      "challenge_id": "ac-02490",
      "length": 510,
      "ok": true,
      "work": 8698
    },
    {
      "certificate_hash": "sha256:2771136543bdaa97f848273295c0c0ae9e39db35568f8d4f67e3edc509b09226",
      "challenge_id": "ac-02972",
      "length": 510,
      "ok": true,
      "work": 8597
    },
    {
      "certificate_hash": "sha256:e8d556c4cccf184e50376994da3ec7afceb27b7aa01815136adab10052bfc993",
      "challenge_id": "ac-06435",
      "length": 510,
      "ok": true,
      "work": 8846
    },
    {
      "certificate_hash": "sha256:591fcae9e5513c26e304fb370fac5a23ba119831baeefa7d26a395ca219e80f1",
      "challenge_id": "ac-09044",
      "length": 517,
      "ok": true,
      "work": 8463
    },
    {
      "certificate_hash": "sha256:99cb25d5618654b88420cfd487f9c5f3bf5373fea1885d7d3f083b09085b5988",
      "challenge_id": "ac-03643",
      "length": 518,
      "ok": true,
      "work": 8791
    },
    {
      "certificate_hash": "sha256:1b90b5d9ca43638934a71e13cf4fa99ce66d1394d579ba099318fad275ad0394",
      "challenge_id": "ac-06742",
      "length": 519,
      "ok": true,
      "work": 9051
    },
    {
      "certificate_hash": "sha256:a1d565d667bf684e8ecdd53db5beef7ab99ffb4f794aa858ac56d3898ce13e85",
      "challenge_id": "ac-04070",
      "length": 520,
      "ok": true,
      "work": 7866
    },
    {
      "certificate_hash": "sha256:4ff2886fe9eb0df126d87f22bc8f24d9f6f940f02638f3810119863f932bb496",
      "challenge_id": "ac-05718",
      "length": 521,
      "ok": true,
      "work": 9124
    },
    {
      "certificate_hash": "sha256:203272fb2d581598e0946fcf36043540895a6a7babd38122f3a7e28739dac89b",
      "challenge_id": "ac-09131",
      "length": 521,
      "ok": true,
      "work": 8911
    },
    {
      "certificate_hash": "sha256:478eea1a32428fb0885527ddf727ed0575c0285e6accb4c58ae677aeb0dd650f",
      "challenge_id": "ac-02239",
      "length": 522,
      "ok": true,
      "work": 8965
    },
    {
      "certificate_hash": "sha256:f9faca690bf17519aaeb68b7e980319959b1d9095975dea4b5d93f63177e2588",
      "challenge_id": "ac-06351",
      "length": 522,
      "ok": true,
      "work": 9219
    },
    {
      "certificate_hash": "sha256:f7fdd4d9ffa48154eb6518ce4c9dc8814eeb0047c2ae1aa4589bb8fa6fed46df",
      "challenge_id": "ac-07083",
      "length": 522,
      "ok": true,
      "work": 9223
    },
    {
      "certificate_hash": "sha256:465801fb9cff1c92ea9a7c935e208bf1a72fdf15be03dc96e6f5cf7c0b39a4e4",
      "challenge_id": "ac-05093",
      "length": 523,
      "ok": true,
      "work": 8474
    },
    {
      "certificate_hash": "sha256:14c69014368fa8fee41f205343d5c986639cb1bd4886e5af8c51e0f378541476",
      "challenge_id": "ac-05239",
      "length": 523,
      "ok": true,
      "work": 8568
    },
    {
      "certificate_hash": "sha256:dfda95d0f2225e7de4f2b6e6f927de81923db3f678aff7f0618e1f02ed96753b",
      "challenge_id": "ac-06642",
      "length": 524,
      "ok": true,
      "work": 8400
    },
    {
      "certificate_hash": "sha256:4d8468893d52101cf1d8ba87165a3be2634b8e633981a697f7ffd0e23dd441e5",
      "challenge_id": "ac-08716",
      "length": 524,
      "ok": true,
      "work": 9140
    },
    {
      "certificate_hash": "sha256:48652c5b8cc69323903b0c7e6d8b623baf1951f0b9fb2ec87b417d8c8b1e072d",
      "challenge_id": "ac-06358",
      "length": 525,
      "ok": true,
      "work": 8453
    },
    {
      "certificate_hash": "sha256:61dafed256370996e9ff8fd4b5fc5326de52eafb9b9523b2581ae768adfda9fe",
      "challenge_id": "ac-03109",
      "length": 526,
      "ok": true,
      "work": 8282
    },
    {
      "certificate_hash": "sha256:5f5ec5b33ef94a573316a4623a9d02711287d640dc5fc22cdbb2895faeacd544",
      "challenge_id": "ac-07379",
      "length": 527,
      "ok": true,
      "work": 9000
    },
    {
      "certificate_hash": "sha256:ab8a6ae73b20da96655cdd9f1e69ba502ccd4f014e0cc23f253ff2b4d97d4c3d",
      "challenge_id": "ac-07530",
      "length": 527,
      "ok": true,
      "work": 9157
    },
    {
      "certificate_hash": "sha256:2662528d9d152b2ed790a7b83275ce8e6119b3a76c8b79d84fe7d163734150f2",
      "challenge_id": "ac-09129",
      "length": 527,
      "ok": true,
      "work": 8050
    },
    {
      "certificate_hash": "sha256:5f6a01f31069b201601b50ef7c1762b2083842855e3de36aa9a46cabd57fea41",
      "challenge_id": "ac-09527",
      "length": 527,
      "ok": true,
      "work": 10568
    },
    {
      "certificate_hash": "sha256:0e673b5c0309d11c9a28eab63bcf2322fcea5cbd8a1008944155772a81750940",
      "challenge_id": "ac-02050",
      "length": 529,
      "ok": true,
      "work": 8875
    },
    {
      "certificate_hash": "sha256:60b2e4d1f2884f54de249e5c210b41117575ba27a169eda6e3e1d5992f595bf0",
      "challenge_id": "ac-00486",
      "length": 530,
      "ok": true,
      "work": 9223
    },
    {
      "certificate_hash": "sha256:c13ea2b1734c5d56aaa60a6b9ccd2c7e722b408dc11cb7c25aa981f882956439",
      "challenge_id": "ac-02939",
      "length": 530,
      "ok": true,
      "work": 8606
    },
    {
      "certificate_hash": "sha256:f58a9cfd0427868223910dd3091caa4930f0b8db92a36305fd1ce43cf2fd2f1f",
      "challenge_id": "ac-10016",
      "length": 533,
      "ok": true,
      "work": 8422
    },
    {
      "certificate_hash": "sha256:1fb1ae76c025e53f707ca8c97446be44472115645961cf3f7f498a556f93a422",
      "challenge_id": "ac-06383",
      "length": 535,
      "ok": true,
      "work": 8578
    },
    {
      "certificate_hash": "sha256:341fb98e00c621c43dfeb2be030fc48f616e2ec8f94bf2b00e42e332f821ce4a",
      "challenge_id": "ac-06256",
      "length": 537,
      "ok": true,
      "work": 8540
    },
    {
      "certificate_hash": "sha256:3b0f5cff94eefbb4996d62d9a514ffb1c5cbee4e2bb17c80ee4e4b998fbd63c3",
      "challenge_id": "ac-01275",
      "length": 540,
      "ok": true,
      "work": 9295
    },
    {
      "certificate_hash": "sha256:3e06f91ca514477ff1301dcd0e665bbd0dc4fc007501849d8ff1cd396aaf8ddd",
      "challenge_id": "ac-05285",
      "length": 540,
      "ok": true,
      "work": 9001
    },
    {
      "certificate_hash": "sha256:1f9be9378a9301876bd44cd33fec2a7adefca4eb2c4863d63bde61e1c1e8cd57",
      "challenge_id": "ac-00017",
      "length": 541,
      "ok": true,
      "work": 9365
    },
    {
      "certificate_hash": "sha256:017b7f4612259883fc569bf9c1f1f3208f0ec224980e3ebdfc1e529e2bf556d1",
      "challenge_id": "ac-07275",
      "length": 541,
      "ok": true,
      "work": 9297
    },
    {
      "certificate_hash": "sha256:c7c6e560cd5c5c9f64c46ee8f610a02e980f5bac1ad828aa92840a265999ee20",
      "challenge_id": "ac-09184",
      "length": 543,
      "ok": true,
      "work": 8729
    },
    {
      "certificate_hash": "sha256:4a44cd30b48142874b06d33b2bde21620048e59bd7dee8444154381aa27905f8",
      "challenge_id": "ac-08133",
      "length": 544,
      "ok": true,
      "work": 9981
    },
    {
      "certificate_hash": "sha256:408d3bf355a7c26644692afed878dea59834e3fd2f7c7b4bcc19d9cc0c530409",
      "challenge_id": "ac-02975",
      "length": 545,
      "ok": true,
      "work": 8244
    },
    {
      "certificate_hash": "sha256:6d779823c9100bf737dd72326e2791b869e88ba978dd78e422a910d689e43ebe",
      "challenge_id": "ac-05316",
      "length": 545,
      "ok": true,
      "work": 9611
    },
    {
      "certificate_hash": "sha256:b6c14c177a7a9c3fa616fec695f02e416bc181ae4f0ff1b7af9fdef21873cc2a",
      "challenge_id": "ac-09688",
      "length": 546,
      "ok": true,
      "work": 9382
    },
    {
      "certificate_hash": "sha256:e07d19c8e069727a56145304278dee9830929da5b40e33ef1093aa4192f6175e",
      "challenge_id": "ac-03352",
      "length": 548,
      "ok": true,
      "work": 8922
    },
    {
      "certificate_hash": "sha256:4fd3fba690ab3ba205a1137fa904bd5f04a98053341baf22a1a615db62c89275",
      "challenge_id": "ac-05900",
      "length": 548,
      "ok": true,
      "work": 9537
    },
    {
      "certificate_hash": "sha256:5f4be9b6abaa86de3205662b6e7497f5e1a2c9581d8efed8456dff04dbc9f79a",
      "challenge_id": "ac-07351",
      "length": 548,
      "ok": true,
      "work": 9766
    },
    {
      "certificate_hash": "sha256:5a593d32b14a20112fe30d55648142089ef0f0842ecd5233fac56fcb32245649",
      "challenge_id": "ac-00318",
      "length": 549,
      "ok": true,
      "work": 8401
    },
    {
      "certificate_hash": "sha256:1c833d891124966ae98050a9a2348aa688bd8a7b053b60fc78684741af46b187",
      "challenge_id": "ac-07948",
      "length": 549,
      "ok": true,
      "work": 9338
    },
    {
      "certificate_hash": "sha256:a46e7c050fd0d0af970aadc9d867c88b6fa73395dfa7824ffbb952872990bddd",
      "challenge_id": "ac-03740",
      "length": 550,
      "ok": true,
      "work": 8942
    },
    {
      "certificate_hash": "sha256:254ab2bdaeb88ea1d8387329a0a7250f5cc9ee986629804d6279717caf48ac2e",
      "challenge_id": "ac-02967",
      "length": 551,
      "ok": true,
      "work": 9517
    },
    {
      "certificate_hash": "sha256:df63af9527c4d27ed2f5562da4e216c0d167cfd9082790d339b9c031020528fa",
      "challenge_id": "ac-03206",
      "length": 551,
      "ok": true,
      "work": 9447
    },
    {
      "certificate_hash": "sha256:7fcde1fd6e8c50592bed300951a5841908ff3e88eacdb9e636606fec0a79087a",
      "challenge_id": "ac-04794",
      "length": 552,
      "ok": true,
      "work": 8543
    },
    {
      "certificate_hash": "sha256:a1c2d368ffe0d3144102cd2159fda8c39f9b64f9ebdc7648294e3ec60c9fca04",
      "challenge_id": "ac-00611",
      "length": 554,
      "ok": true,
      "work": 9699
    },
    {
      "certificate_hash": "sha256:0f2933d59fa3ddd96641d0b8e5e63782a92b8c5ce56f6a1cf559e268d98036dd",
      "challenge_id": "ac-05799",
      "length": 554,
      "ok": true,
      "work": 9585
    },
    {
      "certificate_hash": "sha256:1638f283f6f41a3f61ce03f492deaf2fb13832adf8dcd29f531f71cf9985796a",
      "challenge_id": "ac-05954",
      "length": 554,
      "ok": true,
      "work": 9828
    },
    {
      "certificate_hash": "sha256:78f15417155f23a01fce9727e3f84e67fa774e8887d57214a6b2d57ccf56d48b",
      "challenge_id": "ac-02316",
      "length": 556,
      "ok": true,
      "work": 9163
    },
    {
      "certificate_hash": "sha256:c9cf0d6007549d3b37577310a644c0cfc4b21c4d290a04c84d127bb5830d49ad",
      "challenge_id": "ac-07624",
      "length": 556,
      "ok": true,
      "work": 10860
    },
    {
      "certificate_hash": "sha256:8f740ecc0ae2f124bf558c3ae1ce3c7f48668e39f5f2f0eb46acc13667db1e7c",
      "challenge_id": "ac-09080",
      "length": 556,
      "ok": true,
      "work": 9464
    },
    {
      "certificate_hash": "sha256:258b72f20c81741e3c14611b249a354b226f3ae9b31020697b8f2d2391874032",
      "challenge_id": "ac-05474",
      "length": 557,
      "ok": true,
      "work": 9567
    },
    {
      "certificate_hash": "sha256:28626170a4928798d289bb06badf6b65bbad2bc1a068c5a9cd91124d8cea4d00",
      "challenge_id": "ac-07334",
      "length": 557,
      "ok": true,
      "work": 8416
    },
    {
      "certificate_hash": "sha256:ff4f5f21f5776c14117c44c9c7ea66f080cc3ab6e9a6f273d025744623254fcc",
      "challenge_id": "ac-09717",
      "length": 558,
      "ok": true,
      "work": 9153
    },
    {
      "certificate_hash": "sha256:9db7ac0f03c6945d9eb882c32bed0a402d5af089d0139cd0d4a4b7385c2f4fb4",
      "challenge_id": "ac-06474",
      "length": 560,
      "ok": true,
      "work": 10289
    },
    {
      "certificate_hash": "sha256:5c77e37721732087600e2a3e9481615e70fbdf96281ce3499a69e1b7e135d5b8",
      "challenge_id": "ac-07137",
      "length": 560,
      "ok": true,
      "work": 8721
    },
    {
      "certificate_hash": "sha256:b7d63fb267bcc204e3af34cbc172d7581b757e64cb580bb080fd9daf11daf1c5",
      "challenge_id": "ac-03080",
      "length": 561,
      "ok": true,
      "work": 9666
    },
    {
      "certificate_hash": "sha256:8d462428968f7cf6b7deeaf1761efad125d0ccd66aac25baac7066bd701c5edd",
      "challenge_id": "ac-02423",
      "length": 562,
      "ok": true,
      "work": 9740
    },
    {
      "certificate_hash": "sha256:d7a7f794406cb761f1a11fc17246fcbbf99173e04a34f8f4b5d69110dcdcd710",
      "challenge_id": "ac-05125",
      "length": 562,
      "ok": true,
      "work": 9167
    },
    {
      "certificate_hash": "sha256:0015907b40bd457b3bfa578b2823c978fe2fc9ad927cf58f37fac9bb7bea1256",
      "challenge_id": "ac-05975",
      "length": 562,
      "ok": true,
      "work": 9100
    },
    {
      "certificate_hash": "sha256:2d592afcf078336f91acc86d4e520f5df4d41edad29ec0e0a47ebf117f71054b",
      "challenge_id": "ac-00376",
      "length": 563,
      "ok": true,
      "work": 9757
    },
    {
      "certificate_hash": "sha256:68b0c84597811a50ca65440a9a0ec8688c80614a37b016fb2be0e2465bca09bd",
      "challenge_id": "ac-06810",
      "length": 564,
      "ok": true,
      "work": 8693
    },
    {
      "certificate_hash": "sha256:ccfdb460206db69ed2e65207ab3d9f4ba9b470a66902e8c8c6ad11702f948cf1",
      "challenge_id": "ac-09071",
      "length": 565,
      "ok": true,
      "work": 9823
    },
    {
      "certificate_hash": "sha256:b2d39c299d5797ca81fe38f4d1b872399e3ddb8d7aaa80f485afc3774c588864",
      "challenge_id": "ac-02076",
      "length": 566,
      "ok": true,
      "work": 9681
    },
    {
      "certificate_hash": "sha256:ad0080fb22d743de403f2727fa9aad6c3cb624f5d04f51ca59f59dce79c507f7",
      "challenge_id": "ac-02453",
      "length": 568,
      "ok": true,
      "work": 9035
    },
    {
      "certificate_hash": "sha256:fd64e6b38ebc05fc7cb18701d8e0335fad26b944615986c08b579834669758c7",
      "challenge_id": "ac-08051",
      "length": 570,
      "ok": true,
      "work": 9346
    },
    {
      "certificate_hash": "sha256:3a3d8f6738e2ef6e31486d89ed400380740296f607752ca709b60483d2788418",
      "challenge_id": "ac-01815",
      "length": 571,
      "ok": true,
      "work": 9944
    },
    {
      "certificate_hash": "sha256:c598ad47d67f45e7e398472a7cf006b21b4bfeab3aa681eb32c655ce699e98cc",
      "challenge_id": "ac-00136",
      "length": 573,
      "ok": true,
      "work": 9982
    },
    {
      "certificate_hash": "sha256:a171cc937f9f57d9740a1a78179f279dec0afdb87a5516a27cca45a6dcb75f75",
      "challenge_id": "ac-08956",
      "length": 573,
      "ok": true,
      "work": 9952
    },
    {
      "certificate_hash": "sha256:aa87f83242bd1448886d25cd3239385967dc67a3588fbe0e606a20d65094620f",
      "challenge_id": "ac-08594",
      "length": 574,
      "ok": true,
      "work": 9691
    },
    {
      "certificate_hash": "sha256:e4da07e5352fedf869a69569c2e61d50ca4d95fd8ae286772b07bc218d9aab95",
      "challenge_id": "ac-08893",
      "length": 575,
      "ok": true,
      "work": 10893
    },
    {
      "certificate_hash": "sha256:558976c34bcc53d633d321cd483510ca02318698f339da23d2c93213ca90f4e7",
      "challenge_id": "ac-00487",
      "length": 577,
      "ok": true,
      "work": 9604
    },
    {
      "certificate_hash": "sha256:ae013cfb9af44aedcf4576f58c5dafa9b29f1a9db7de1682c67c9f06ad1b09a3",
      "challenge_id": "ac-01639",
      "length": 578,
      "ok": true,
      "work": 9625
    },
    {
      "certificate_hash": "sha256:25bbd0a8c31993dffdcdaad69e512f72882815e6c60124e85e319c6a1f063d2b",
      "challenge_id": "ac-03566",
      "length": 579,
      "ok": true,
      "work": 9222
    },
    {
      "certificate_hash": "sha256:127a3c4d9654a6d49e8bdeb00dabfee6962865041d292dc53ff00a39bd3dc48d",
      "challenge_id": "ac-06907",
      "length": 579,
      "ok": true,
      "work": 10562
    },
    {
      "certificate_hash": "sha256:47f768fded1f1bf0e13cb6751aaee8057c280025ebcd6dacea55ae3e670deb56",
      "challenge_id": "ac-08513",
      "length": 579,
      "ok": true,
      "work": 9681
    },
    {
      "certificate_hash": "sha256:2ed5f2e550b601dcb6bda0b1eb0da3830055eaaafb4f83c43a3ae026e4fd0a08",
      "challenge_id": "ac-03461",
      "length": 580,
      "ok": true,
      "work": 10068
    },
    {
      "certificate_hash": "sha256:dee35aaae8892a3e4eda9c9ac2957ea498d41f50b2337c2f8b8f6a0fd0ce2e73",
      "challenge_id": "ac-07582",
      "length": 580,
      "ok": true,
      "work": 10146
    },
    {
      "certificate_hash": "sha256:2095c709f9c08121d12f761df06771b5c933a8faefd737aed22addbbc7ca1000",
      "challenge_id": "ac-05641",
      "length": 581,
      "ok": true,
      "work": 8970
    },
    {
      "certificate_hash": "sha256:4021507cf480fb17f9bdbf26ed374eae011247434d517484994c4428951b44ea",
      "challenge_id": "ac-02795",
      "length": 583,
      "ok": true,
      "work": 9540
    },
    {
      "certificate_hash": "sha256:1c169b330cdd057a393a6115761da8bd33519fe9d8e9b3a256d96bbf79e6f4dc",
      "challenge_id": "ac-05444",
      "length": 586,
      "ok": true,
      "work": 10201
    },
    {
      "certificate_hash": "sha256:4867a8c4b73d2af7df915d1a4833444fc37e17879c5f793eafd0b616886185ad",
      "challenge_id": "ac-05078",
      "length": 587,
      "ok": true,
      "work": 11869
    },
    {
      "certificate_hash": "sha256:e02533f1c2e7b6e583145d7406822c94248441767eca1004500d07e0a353c730",
      "challenge_id": "ac-07992",
      "length": 588,
      "ok": true,
      "work": 9566
    },
    {
      "certificate_hash": "sha256:48d684d2ce800bfdffc5ad4f33d1c1907c0637e33e3c9ed5c7a37fa81978ea12",
      "challenge_id": "ac-08000",
      "length": 588,
      "ok": true,
      "work": 10101
    },
    {
      "certificate_hash": "sha256:ccaf597faf45d7eb2b9b412b93506d8f51129283e6ced9d8fe06e2f1f3f4facd",
      "challenge_id": "ac-08143",
      "length": 588,
      "ok": true,
      "work": 10147
    },
    {
      "certificate_hash": "sha256:0093cebfb3ec4662705b6a7350899d7cb737e4abe2732c4dfa40333c57c8348f",
      "challenge_id": "ac-01196",
      "length": 590,
      "ok": true,
      "work": 10157
    },
    {
      "certificate_hash": "sha256:f619d82dfba4079cead7aa48fbf3910daf5617d74944836514b26080caf091cc",
      "challenge_id": "ac-05835",
      "length": 590,
      "ok": true,
      "work": 9974
    },
    {
      "certificate_hash": "sha256:161beb5c12aedcd5f0482b91d5fdbe46a8de5b677873433b6609beea5cc67d41",
      "challenge_id": "ac-04238",
      "length": 591,
      "ok": true,
      "work": 10280
    },
    {
      "certificate_hash": "sha256:ba85f9e52edd8c87a6db11d4a4bf8d8fc6ae7c2c36cbb3f7b467245381c920ae",
      "challenge_id": "ac-06867",
      "length": 591,
      "ok": true,
      "work": 9892
    },
    {
      "certificate_hash": "sha256:f841ad32189f304cacaf2277ce6ab80d3124eb06e3098ddea025a427b34335cf",
      "challenge_id": "ac-08355",
      "length": 591,
      "ok": true,
      "work": 10134
    },
    {
      "certificate_hash": "sha256:c567d20577928841bf31b6030e18e58dd5e76e857960b8bc01dfbcfaed16c8a1",
      "challenge_id": "ac-01747",
      "length": 592,
      "ok": true,
      "work": 10251
    },
    {
      "certificate_hash": "sha256:775964a10542b5f9260db6e579c2d085ea395e9c4ef77ecf7e664fe9e6ab4756",
      "challenge_id": "ac-04333",
      "length": 595,
      "ok": true,
      "work": 10505
    },
    {
      "certificate_hash": "sha256:430092734a26a6125b5596fe56b5432c26abe1b5cddd793171450aab0f6aabb9",
      "challenge_id": "ac-01028",
      "length": 596,
      "ok": true,
      "work": 10006
    },
    {
      "certificate_hash": "sha256:30d45aaf164f44bdfe2feff5ae23e361009e424e288e5e9fe0ba458a0534c98d",
      "challenge_id": "ac-01029",
      "length": 596,
      "ok": true,
      "work": 10408
    },
    {
      "certificate_hash": "sha256:8e65b9d7e2d81c3648d50fbb054dd31a5300a2c433d16013414b6c5a6c9e599e",
      "challenge_id": "ac-03142",
      "length": 596,
      "ok": true,
      "work": 9738
    },
    {
      "certificate_hash": "sha256:65ad1c7fbf97a86af23af3d17e928b9f111417017e55d7ebcdd6b3a994ed4254",
      "challenge_id": "ac-03437",
      "length": 596,
      "ok": true,
      "work": 10565
    },
    {
      "certificate_hash": "sha256:39b19ed864082c7bbb0bf8cbd862ff8b9d43232dfc921717e96ac5f0a3a5ea1b",
      "challenge_id": "ac-09211",
      "length": 597,
      "ok": true,
      "work": 10113
    },
    {
      "certificate_hash": "sha256:641ab6b75315e05ae66ca1d6a3e9cc256447a1633e29a6f1da292ffe2d6ce9f3",
      "challenge_id": "ac-04767",
      "length": 598,
      "ok": true,
      "work": 9550
    },
    {
      "certificate_hash": "sha256:aa0c7255d34bff70e6e0d7dbeabdfd1b41b04ea82a7d3c3cd2e4ffe844f90a8c",
      "challenge_id": "ac-09869",
      "length": 598,
      "ok": true,
      "work": 11230
    },
    {
      "certificate_hash": "sha256:79b9653417c9b9c6b146908e3371f6721358d26fdc5a03f031729bf74207a5da",
      "challenge_id": "ac-06426",
      "length": 599,
      "ok": true,
      "work": 10650
    },
    {
      "certificate_hash": "sha256:49dd12426033d0f9d7afb832c061eb114d36e03d323c33c28d28770f801d0f49",
      "challenge_id": "ac-08400",
      "length": 599,
      "ok": true,
      "work": 10624
    },
    {
      "certificate_hash": "sha256:8b6a41ad78ef187f0369a83a9c9288b54107037d8f1d466ae125eae8011f8de7",
      "challenge_id": "ac-00362",
      "length": 600,
      "ok": true,
      "work": 10664
    },
    {
      "certificate_hash": "sha256:af5d7cb73074cd6bef050d50b3f35fcae8ffd23eb058d7177649e1506cbbfb32",
      "challenge_id": "ac-09669",
      "length": 600,
      "ok": true,
      "work": 9847
    },
    {
      "certificate_hash": "sha256:dd36f773d9df252e48659769f6b9f5687cac23243335875309312b852e118fba",
      "challenge_id": "ac-05021",
      "length": 601,
      "ok": true,
      "work": 10462
    },
    {
      "certificate_hash": "sha256:392def9ccbfc1e55bd123e98ea3585f03277a366e64b9c70d3eaf40b601462b2",
      "challenge_id": "ac-04497",
      "length": 603,
      "ok": true,
      "work": 9911
    },
    {
      "certificate_hash": "sha256:d0f9ea9770f25dd5c6913b6a3eec872c771885a59e02584371238489414d3d76",
      "challenge_id": "ac-07510",
      "length": 609,
      "ok": true,
      "work": 10747
    },
    {
      "certificate_hash": "sha256:988eb1895557832f4aab19e24fe22e273826c0e9e6e2a87b7cafbb6572ad25ac",
      "challenge_id": "ac-09475",
      "length": 610,
      "ok": true,
      "work": 10826
    },
    {
      "certificate_hash": "sha256:f8baf8b159394410f6ce87188d005687690995d643771463519928033c96ec66",
      "challenge_id": "ac-06689",
      "length": 611,
      "ok": true,
      "work": 10591
    },
    {
      "certificate_hash": "sha256:2ebd6cca5726c5932c6eb20c7ddb9f4612349f7dca9b8d8a76c7abd3eeabcd7e",
      "challenge_id": "ac-07645",
      "length": 611,
      "ok": true,
      "work": 10801
    },
    {
      "certificate_hash": "sha256:14925f47d61ab67e62acb19aac1413367a75322a714648817c14c23f3658b7fe",
      "challenge_id": "ac-07867",
      "length": 612,
      "ok": true,
      "work": 10601
    },
    {
      "certificate_hash": "sha256:922eae1096bee91c0727ecd7dcd5db8a31c1b648dc04612f0085002cdec53849",
      "challenge_id": "ac-09436",
      "length": 612,
      "ok": true,
      "work": 9984
    },
    {
      "certificate_hash": "sha256:a4f7434236d2ba88eca588b81344e417b9dfc1d12877b79653066625405b8d21",
      "challenge_id": "ac-00536",
      "length": 613,
      "ok": true,
      "work": 10845
    },
    {
      "certificate_hash": "sha256:1d07b4818d1ea3069b15462277000b48b531aae69fbecb7795043571accafbdf",
      "challenge_id": "ac-03635",
      "length": 614,
      "ok": true,
      "work": 10788
    },
    {
      "certificate_hash": "sha256:74dccbcf6f59b1240c46c6a49c2cd0dc1a6c34cd3853ad7b06b38e80fc102d84",
      "challenge_id": "ac-03941",
      "length": 616,
      "ok": true,
      "work": 10619
    },
    {
      "certificate_hash": "sha256:2538081617723946a58e3d701fbcf7b34cdae6e455cdb39e804d073537326d12",
      "challenge_id": "ac-04634",
      "length": 616,
      "ok": true,
      "work": 9716
    },
    {
      "certificate_hash": "sha256:d530109d1da834c0eaacbf35b6fe379e8fef0a610a10cc8efdcd990f386e01ce",
      "challenge_id": "ac-05311",
      "length": 617,
      "ok": true,
      "work": 10802
    },
    {
      "certificate_hash": "sha256:03d05871321b755a61b822e262e97baaae64bd651c9c932e971f48c8ba421b59",
      "challenge_id": "ac-01461",
      "length": 619,
      "ok": true,
      "work": 11689
    },
    {
      "certificate_hash": "sha256:52a8fb52c7ef2bab0f9456393c7be66f9cd4d94f2b190dd30f269839d3cce612",
      "challenge_id": "ac-02699",
      "length": 619,
      "ok": true,
      "work": 10700
    },
    {
      "certificate_hash": "sha256:0acf611a4c09f907939345bc0bf8806e5e1ca81b9d6ebdbc6132550caa2c37fb",
      "challenge_id": "ac-04073",
      "length": 619,
      "ok": true,
      "work": 11066
    },
    {
      "certificate_hash": "sha256:4d25b5570a108a1ff55a1491076df89d1ffb5b8339adb0ee88b4ab745bf0b1c1",
      "challenge_id": "ac-02023",
      "length": 622,
      "ok": true,
      "work": 10863
    },
    {
      "certificate_hash": "sha256:76f2a45ece0a9529f1d6a3c62d4e40d64c2904b6571ab029fe56f3bdea361e33",
      "challenge_id": "ac-04483",
      "length": 622,
      "ok": true,
      "work": 10830
    },
    {
      "certificate_hash": "sha256:ee7df0ccfee478495e97c2a00e3bebc02070f75b78fa0192cdbd9c0facf2e949",
      "challenge_id": "ac-09823",
      "length": 624,
      "ok": true,
      "work": 10875
    },
    {
      "certificate_hash": "sha256:8d3202199c2e2e59dd26e0782ee1c4f28e160238cf0364817307158d8729716e",
      "challenge_id": "ac-01012",
      "length": 626,
      "ok": true,
      "work": 10909
    },
    {
      "certificate_hash": "sha256:b01913b8d7bf8eb3596685bfb58a691da0332d2836c36addacc1553ad188a0f9",
      "challenge_id": "ac-01133",
      "length": 627,
      "ok": true,
      "work": 10193
    },
    {
      "certificate_hash": "sha256:c660e0d08f154908733ac5663924073386e3ca8e04ec26f4f78c444035569bad",
      "challenge_id": "ac-08493",
      "length": 627,
      "ok": true,
      "work": 10254
    },
    {
      "certificate_hash": "sha256:0b4572e85c96ddb36134a211ba563d7be23fd48bf7adc41980c3f8f8ad2a3901",
      "challenge_id": "ac-09165",
      "length": 629,
      "ok": true,
      "work": 11023
    },
    {
      "certificate_hash": "sha256:fd804a50dad0d7fa2001a007cc8a5cca5a9c31492b374ae2380af2d35dbcb315",
      "challenge_id": "ac-02701",
      "length": 630,
      "ok": true,
      "work": 9898
    },
    {
      "certificate_hash": "sha256:37a348b1bd09dfde65e2ada3fabfe8b1a35ea9b7424edbce76b4efb91c450fc3",
      "challenge_id": "ac-00780",
      "length": 631,
      "ok": true,
      "work": 10988
    },
    {
      "certificate_hash": "sha256:9a24f388a8aa4fa30fff0d142cb7a8e27e3e72dfbe63a00ad3be254258dba88d",
      "challenge_id": "ac-05805",
      "length": 634,
      "ok": true,
      "work": 11157
    },
    {
      "certificate_hash": "sha256:88a9c1f6c0edccc9545cebfff854842b9903d328b59811b8bd28c303cf3a5b76",
      "challenge_id": "ac-08080",
      "length": 635,
      "ok": true,
      "work": 11850
    },
    {
      "certificate_hash": "sha256:bd6182b118dec4e6dad93c081359aa37de3b5e678e05f0b3906393cfbdce64ce",
      "challenge_id": "ac-07043",
      "length": 636,
      "ok": true,
      "work": 11624
    },
    {
      "certificate_hash": "sha256:9a25a19782dc1fea7a5492c4261028876b992fa98b944b4ba594f51d6faaa05d",
      "challenge_id": "ac-01085",
      "length": 637,
      "ok": true,
      "work": 10859
    },
    {
      "certificate_hash": "sha256:67e5b5ff269197b51fb73a22fc50ef6f17c67e0ab9a25830bb3e59a91d05e7c5",
      "challenge_id": "ac-05693",
      "length": 638,
      "ok": true,
      "work": 11442
    },
    {
      "certificate_hash": "sha256:e6c217757bac10899f374dbe3540a0899272b28eed90fc889becb5ad453a0e1c",
      "challenge_id": "ac-03305",
      "length": 639,
      "ok": true,
      "work": 13244
    },
    {
      "certificate_hash": "sha256:2503d2eeb51614059765e044e7040493035e5df01e6f3889ae26e91574f2037a",
      "challenge_id": "ac-00950",
      "length": 640,
      "ok": true,
      "work": 10604
    },
    {
      "certificate_hash": "sha256:7d46b6c2c724510ab0a8fc553dd3256afe796d9909cdd3a17620006be9ccde8b",
      "challenge_id": "ac-05160",
      "length": 640,
      "ok": true,
      "work": 10525
    },
    {
      "certificate_hash": "sha256:456507bfceb37320f3ac98be3a3df266c0fe49d0243263bc97ff35d2f5bf9920",
      "challenge_id": "ac-09150",
      "length": 641,
      "ok": true,
      "work": 11178
    },
    {
      "certificate_hash": "sha256:e645b6299150ae9576dafffe27313ca8610d4f488a0f2355aaf7542002292149",
      "challenge_id": "ac-09531",
      "length": 641,
      "ok": true,
      "work": 10374
    },
    {
      "certificate_hash": "sha256:f1752deb94f59aa5e02cd2811f531266fea7caeabf9346ae24c9cc51e2243117",
      "challenge_id": "ac-00385",
      "length": 643,
      "ok": true,
      "work": 9553
    },
    {
      "certificate_hash": "sha256:8f8b9efe985e626886012c8b485dadece4534f3bbb6bc6a3cd78f6df71ae0dec",
      "challenge_id": "ac-03617",
      "length": 644,
      "ok": true,
      "work": 10385
    },
    {
      "certificate_hash": "sha256:ffc7705f22df4d290a257f368c8a20998a6b48b553252c069358fe096bd10b10",
      "challenge_id": "ac-04581",
      "length": 644,
      "ok": true,
      "work": 10801
    },
    {
      "certificate_hash": "sha256:1c1c7860546dbe138a4d658a47c3ec45639e9091100d9bf5e63fcc4e50cc2111",
      "challenge_id": "ac-03041",
      "length": 645,
      "ok": true,
      "work": 11656
    },
    {
      "certificate_hash": "sha256:448b78692f5e74fa211e4513e625763dfb02d441ef305048b0ad455ce8c559ca",
      "challenge_id": "ac-03917",
      "length": 645,
      "ok": true,
      "work": 11381
    },
    {
      "certificate_hash": "sha256:d174cb09d402df63a45c197d0daa07ba253275129460512b84730b7a45c07040",
      "challenge_id": "ac-09240",
      "length": 645,
      "ok": true,
      "work": 10456
    },
    {
      "certificate_hash": "sha256:916e17623b32197b873f2667a4421705fe9e144938a7147891f153edb52cbf14",
      "challenge_id": "ac-00217",
      "length": 647,
      "ok": true,
      "work": 10310
    },
    {
      "certificate_hash": "sha256:3ef5fef99a8d647e299605d65ef4d9f0308c753a2a5e36083d55ca9b91648177",
      "challenge_id": "ac-00713",
      "length": 647,
      "ok": true,
      "work": 10882
    },
    {
      "certificate_hash": "sha256:87e20150012fec8fa77c0989ebc0a6db09f0ca5d13acc5d86a352ea35e49564b",
      "challenge_id": "ac-03378",
      "length": 647,
      "ok": true,
      "work": 12934
    },
    {
      "certificate_hash": "sha256:e48820aa26411153606abd2dd7667b6e3a1bd4e640d7ad7f6e22925348913182",
      "challenge_id": "ac-00626",
      "length": 649,
      "ok": true,
      "work": 11015
    },
    {
      "certificate_hash": "sha256:088005adfe881dee17136fb7fb39b151266d965355a569e88d23e8de7f43edea",
      "challenge_id": "ac-06579",
      "length": 651,
      "ok": true,
      "work": 11375
    },
    {
      "certificate_hash": "sha256:fa755a94b3e2144f3af8acef0784d1d3502a2dc8343bed5f0242154269b4d786",
      "challenge_id": "ac-06588",
      "length": 652,
      "ok": true,
      "work": 10608
    },
    {
      "certificate_hash": "sha256:c0522c7f01d5c432276aeb3af8492ebc4b001bf8a13bd0aa6f3b3a0cc3856b99",
      "challenge_id": "ac-02517",
      "length": 655,
      "ok": true,
      "work": 11025
    },
    {
      "certificate_hash": "sha256:fc0a05e2d0809c8e2d352715859eb6cf3ad5cd51c7eeb26c1d92de5a8effdba0",
      "challenge_id": "ac-00557",
      "length": 658,
      "ok": true,
      "work": 10710
    },
    {
      "certificate_hash": "sha256:113fb30aa1dc1339411c4597de7b727ca24bcb413bd21098eb5a06791776b541",
      "challenge_id": "ac-02501",
      "length": 658,
      "ok": true,
      "work": 10865
    },
    {
      "certificate_hash": "sha256:0b60872bb13bf0f41b287fa66848cf8e3bcb0455aecf4957a9db05f11424859c",
      "challenge_id": "ac-04905",
      "length": 658,
      "ok": true,
      "work": 11557
    },
    {
      "certificate_hash": "sha256:bdd2e769e3bcd27846af0fc5060eb5f9094f260f48f46f266a4b46a7351bdfc8",
      "challenge_id": "ac-00057",
      "length": 660,
      "ok": true,
      "work": 11227
    },
    {
      "certificate_hash": "sha256:3448f8ec1d6fcbc144b0c7289cc819206ceb1e33266dbe3448cdd5a975610ef1",
      "challenge_id": "ac-08127",
      "length": 660,
      "ok": true,
      "work": 11532
    },
    {
      "certificate_hash": "sha256:7f0a6f53b7b9c05174230bd954ab77917c47f6f5f17e34ce6d8cf4b2819cabc8",
      "challenge_id": "ac-09385",
      "length": 660,
      "ok": true,
      "work": 11870
    },
    {
      "certificate_hash": "sha256:e3c6b89f7ba2018a5633f6430d5851ed59aee90dd646d96a7152ff63b6dbeb9b",
      "challenge_id": "ac-03370",
      "length": 661,
      "ok": true,
      "work": 11608
    },
    {
      "certificate_hash": "sha256:47c848dad3fae1eb5292a217cf8d9a643b686d10b6379dd0c13dadced8601674",
      "challenge_id": "ac-03702",
      "length": 662,
      "ok": true,
      "work": 13066
    },
    {
      "certificate_hash": "sha256:23b3d4a85b490f8e24a3f5616e586deb09849ad1dc46444d20b2d50c3220cd2f",
      "challenge_id": "ac-02156",
      "length": 663,
      "ok": true,
      "work": 11843
    },
    {
      "certificate_hash": "sha256:3b233d18b8392b71af6592b996df8392431648634b229e50aed9277cc1d8aaf0",
      "challenge_id": "ac-07373",
      "length": 665,
      "ok": true,
      "work": 10813
    },
    {
      "certificate_hash": "sha256:9e6defc725b7cac9de414a87254fcc681597700419fc5a0b28ff8ad724d0313f",
      "challenge_id": "ac-08081",
      "length": 665,
      "ok": true,
      "work": 10870
    },
    {
      "certificate_hash": "sha256:3321952722609740e07ca763e832e36ff5504f2198721bc15efae946e2300ec5",
      "challenge_id": "ac-02628",
      "length": 667,
      "ok": true,
      "work": 11279
    },
    {
      "certificate_hash": "sha256:9763b14e68671061dbfce5797d1410f3e595b845f46a42a07e216031ee3f3c35",
      "challenge_id": "ac-05529",
      "length": 667,
      "ok": true,
      "work": 11711
    },
    {
      "certificate_hash": "sha256:0f8faef4f7d9e73b7f32da722480926b745fa9d7a00ef75e58be874956d1c186",
      "challenge_id": "ac-04881",
      "length": 668,
      "ok": true,
      "work": 11467
    },
    {
      "certificate_hash": "sha256:b27c70e2e0155f3e6b4af6192f2e86addd2d9714c5ae2493367409e45be103eb",
      "challenge_id": "ac-05162",
      "length": 669,
      "ok": true,
      "work": 10965
    },
    {
      "certificate_hash": "sha256:c98cef52f436b58e95337645dce89bf9279d1d4a853bb047a647bd9dbe6a4935",
      "challenge_id": "ac-07972",
      "length": 669,
      "ok": true,
      "work": 11663
    },
    {
      "certificate_hash": "sha256:f2695c998ada1fe2dcbc77fd9b4326fb5ea0ce0097c3d293e2d5fe9ae1645f4d",
      "challenge_id": "ac-09469",
      "length": 670,
      "ok": true,
      "work": 16121
    },
    {
      "certificate_hash": "sha256:fa429baf1a801a28b04c6fa06b1d2f37a2ac17d9ff812ed4ff5c51b1eb2b8879",
      "challenge_id": "ac-08824",
      "length": 671,
      "ok": true,
      "work": 11954
    },
    {
      "certificate_hash": "sha256:32d96b0a9c507cb46a86595b5538c3a7ddc5b2826b0c4859f6754b4c135f7393",
      "challenge_id": "ac-03243",
      "length": 672,
      "ok": true,
      "work": 11228
    },
    {
      "certificate_hash": "sha256:6693758953add9ca165428c89cdedea44ff928f43bcbeb3201596966e39e6e48",
      "challenge_id": "ac-02957",
      "length": 673,
      "ok": true,
      "work": 10760
    },
    {
      "certificate_hash": "sha256:588595227eab984d7e587be6afc3a7b271f0879662049685e8eb2aab956d9571",
      "challenge_id": "ac-00252",
      "length": 676,
      "ok": true,
      "work": 10410
    },
    {
      "certificate_hash": "sha256:11172f91af64f41e740136307c5b25e1003a158bc982b1ebf2a1015fc687ea4c",
      "challenge_id": "ac-01099",
      "length": 676,
      "ok": true,
      "work": 11103
    },
    {
      "certificate_hash": "sha256:e695135f3cb75365b2f42346a47297fb8ecc2f51dbb22a84f84165e588a80386",
      "challenge_id": "ac-08244",
      "length": 677,
      "ok": true,
      "work": 11412
    },
    {
      "certificate_hash": "sha256:9d924885e106fcccd37583ee4ce24dbaedab61713780df7c5aaa440df635e4cb",
      "challenge_id": "ac-02064",
      "length": 679,
      "ok": true,
      "work": 11881
    },
    {
      "certificate_hash": "sha256:63ed9163553e6f32a627b739d81067e9c34ce949697b5aed3a3598b7a47e4f0e",
      "challenge_id": "ac-03939",
      "length": 680,
      "ok": true,
      "work": 12257
    },
    {
      "certificate_hash": "sha256:f0235689bd9c189836bc3322668e5e7d93e1b6c4be2a169da65c29159941fcef",
      "challenge_id": "ac-08858",
      "length": 683,
      "ok": true,
      "work": 12321
    },
    {
      "certificate_hash": "sha256:1bae96d8a10645266b9e20bb1a1a04360fa994ce12105d1a183d60f6f1c5bdb3",
      "challenge_id": "ac-00092",
      "length": 685,
      "ok": true,
      "work": 11898
    },
    {
      "certificate_hash": "sha256:49d1071b291a8ff8004571cc543595d9e8ca9b318cc7e5c95e64d52c3b6b86ca",
      "challenge_id": "ac-00384",
      "length": 685,
      "ok": true,
      "work": 13611
    },
    {
      "certificate_hash": "sha256:b2f1d0059e6dec840daacf014a39af0345f8cc88524286fda39c1c970c20460e",
      "challenge_id": "ac-01943",
      "length": 685,
      "ok": true,
      "work": 11222
    },
    {
      "certificate_hash": "sha256:60ecdb5694eef2ebdc452fe7b1c2f44cab387c57cb87a688b5a3f35afc075b3b",
      "challenge_id": "ac-03490",
      "length": 686,
      "ok": true,
      "work": 12097
    },
    {
      "certificate_hash": "sha256:14c0a3c6dff8385676229f2436c77c7b40de605ef30b33c74d4fa0597a038ef7",
      "challenge_id": "ac-09331",
      "length": 687,
      "ok": true,
      "work": 12154
    },
    {
      "certificate_hash": "sha256:a8b09098013ea2060f5076da2ae18e2630dc6983d99de974c85ba66edb7b3ec1",
      "challenge_id": "ac-00478",
      "length": 691,
      "ok": true,
      "work": 11638
    },
    {
      "certificate_hash": "sha256:537af6b5621f69fc7558d48b9e74e48c588d3f1d051f1635a63efe9624bbdedc",
      "challenge_id": "ac-02920",
      "length": 691,
      "ok": true,
      "work": 12833
    },
    {
      "certificate_hash": "sha256:954716aedeb993fe7a535b29839980589290acf06a6550002d1e4553d0ab3702",
      "challenge_id": "ac-04871",
      "length": 691,
      "ok": true,
      "work": 12037
    },
    {
      "certificate_hash": "sha256:589b50d5296be90a1c54a68a2fd30b7f907462eb2e09c833ed1c21ac6a5ee909",
      "challenge_id": "ac-03087",
      "length": 692,
      "ok": true,
      "work": 14484
    },
    {
      "certificate_hash": "sha256:125a72d6f6b5b1b7a50cb6c3898a846eabd6218708e9140e62adfd4d525505ff",
      "challenge_id": "ac-00736",
      "length": 693,
      "ok": true,
      "work": 11894
    },
    {
      "certificate_hash": "sha256:3f1884bc6d187430618e489850d5a280721cc041bcdf85b93a32dfa220524414",
      "challenge_id": "ac-07337",
      "length": 695,
      "ok": true,
      "work": 14199
    },
    {
      "certificate_hash": "sha256:cfb8a777e8c86b236900461bcb07eb7e5f14e577f2b7b2b6b85aa08a373d25a3",
      "challenge_id": "ac-08877",
      "length": 695,
      "ok": true,
      "work": 11673
    },
    {
      "certificate_hash": "sha256:325eb6ef53c1af91f0a2c67c9feb3e7aa085a332de67895f40a88e38a1a8404e",
      "challenge_id": "ac-07007",
      "length": 697,
      "ok": true,
      "work": 11027
    },
    {
      "certificate_hash": "sha256:5d41ed653857f037d6c5d1dd66866feabe01a2853f3119b610ab6ae2bca9d3ba",
      "challenge_id": "ac-03082",
      "length": 698,
      "ok": true,
      "work": 11405
    },
    {
      "certificate_hash": "sha256:677db446a919abb36ccff1c7f9179f89db30a9225d8106ad8dd3fb525553da5f",
      "challenge_id": "ac-03217",
      "length": 699,
      "ok": true,
      "work": 11207
    },
    {
      "certificate_hash": "sha256:54ccd66e1cfcad78d8c02a3b752dc16a1c056f09a392c477b40367549e98c600",
      "challenge_id": "ac-08520",
      "length": 699,
      "ok": true,
      "work": 12629
    },
    {
      "certificate_hash": "sha256:d6b96dd40c4cca03a343e201e7248f48f2fae99e02f6087960130aace536b3de",
      "challenge_id": "ac-09280",
      "length": 701,
      "ok": true,
      "work": 10846
    },
    {
      "certificate_hash": "sha256:d5e781d7b0bfc54770da303982f0a83442dfe8ad9cd45de5f9a4771303cfbcf4",
      "challenge_id": "ac-05554",
      "length": 703,
      "ok": true,
      "work": 12351
    },
    {
      "certificate_hash": "sha256:d1226e83217f0d7446922607b038afa4a5843331265a688e7b94d994bb868036",
      "challenge_id": "ac-03450",
      "length": 705,
      "ok": true,
      "work": 12505
    },
    {
      "certificate_hash": "sha256:fa7e9f5bd0dd0a5fefd3f79c9a59e39bf7875b484eb3e4fda6847391a95a163b",
      "challenge_id": "ac-06359",
      "length": 707,
      "ok": true,
      "work": 12501
    },
    {
      "certificate_hash": "sha256:8605e3d2194d51bb2140fc51a257dab1ec88a0860ed4a2c98246712697dbc106",
      "challenge_id": "ac-09298",
      "length": 710,
      "ok": true,
      "work": 13172
    },
    {
      "certificate_hash": "sha256:74d5e8b16f36c9facbefffe3745c50ae0098c4c659782a51a835af09d5337cd7",
      "challenge_id": "ac-09036",
      "length": 711,
      "ok": true,
      "work": 13692
    },
    {
      "certificate_hash": "sha256:61fdb308cb0804fe38e92e4d477560e7ef888a720372c35fa1184cc9c70b91a4",
      "challenge_id": "ac-07416",
      "length": 712,
      "ok": true,
      "work": 11572
    },
    {
      "certificate_hash": "sha256:b77a36b0e55f56ad83fd4b383b95d6f5dee99088d6fec71347039667e6896277",
      "challenge_id": "ac-00560",
      "length": 713,
      "ok": true,
      "work": 11448
    },
    {
      "certificate_hash": "sha256:843f809ffe0a0b58e006a9a1edc033fb9b0297ff292974eb4679ef66da929925",
      "challenge_id": "ac-02128",
      "length": 719,
      "ok": true,
      "work": 12164
    },
    {
      "certificate_hash": "sha256:9f8ef7b4870ce37251ffb2a005aaa4171fa9a382425c3494f191dfabc2940ab8",
      "challenge_id": "ac-06461",
      "length": 720,
      "ok": true,
      "work": 14519
    },
    {
      "certificate_hash": "sha256:b83c8fdd14bf4da52ba6f825e860ed4a29ec6b82fcdfd5673e3024af5c3395a4",
      "challenge_id": "ac-07662",
      "length": 720,
      "ok": true,
      "work": 12893
    }
  ]
}
```

## `submission/ac/part-03.txt`

Solution lines: 354. Bytes: 871494. sha256: `54885a4420bf3e6aac07b9c6e1c1abe798e6afe9a2c5e6524c8a103da3131344`. Exit code: 0.

```json
{
  "accepted": true,
  "results": [
    {
      "certificate_hash": "sha256:378e765b28e6ce40cb8b6ed6fc62f552d9fa419618563949c6f4424ce1633f25",
      "challenge_id": "ac-05556",
      "length": 722,
      "ok": true,
      "work": 12659
    },
    {
      "certificate_hash": "sha256:87d09f030b71c849b545e5755c4f10254a7fb6f8a82210275c2ceb76d7d6562f",
      "challenge_id": "ac-06536",
      "length": 724,
      "ok": true,
      "work": 11926
    },
    {
      "certificate_hash": "sha256:71a15798ee8ae7ef2bd292e866b61b78f42be55d54eeb429981cec37f8fd1fb3",
      "challenge_id": "ac-02214",
      "length": 726,
      "ok": true,
      "work": 11773
    },
    {
      "certificate_hash": "sha256:e9ec7d53c1ee7fafcc492d460a88d8c402e804bafc5136e15344f3be08a8c5b5",
      "challenge_id": "ac-09035",
      "length": 728,
      "ok": true,
      "work": 12588
    },
    {
      "certificate_hash": "sha256:b1d2258ae4fd826aac088f8516d37d01c0e373197f9c44bcb7ac2e02f914c90a",
      "challenge_id": "ac-07203",
      "length": 729,
      "ok": true,
      "work": 13091
    },
    {
      "certificate_hash": "sha256:557470ce21dae75a1b098e2073850f3eb8ece70d41cde81e51d9e13e9b8498ff",
      "challenge_id": "ac-01084",
      "length": 731,
      "ok": true,
      "work": 11775
    },
    {
      "certificate_hash": "sha256:c26e2231751ad32a4b5c4b274c2b561d887e9bdc419434355c790683aa4f05f6",
      "challenge_id": "ac-09277",
      "length": 732,
      "ok": true,
      "work": 12596
    },
    {
      "certificate_hash": "sha256:1cdd02d8277737463a27cac49421f2c5920fda373e4af2be5da8761888c9ae98",
      "challenge_id": "ac-09269",
      "length": 734,
      "ok": true,
      "work": 12888
    },
    {
      "certificate_hash": "sha256:bc665512d2ae17002ba31197f6f431522791f52e75079b816da3de661c4767d1",
      "challenge_id": "ac-06963",
      "length": 739,
      "ok": true,
      "work": 11912
    },
    {
      "certificate_hash": "sha256:615e4ce676032ee4e8726578259cccdc068c44f28b801814f6537dbc540953e4",
      "challenge_id": "ac-09941",
      "length": 742,
      "ok": true,
      "work": 13172
    },
    {
      "certificate_hash": "sha256:138cdb262ba5ec4d014b354a32957531ee6b0196bbdbc7dbf88362702c3e9993",
      "challenge_id": "ac-05340",
      "length": 748,
      "ok": true,
      "work": 13304
    },
    {
      "certificate_hash": "sha256:bad5de218fd065678da43b409bd1fb2797a1f53fd5d39ef62469737ec1a6857c",
      "challenge_id": "ac-06227",
      "length": 749,
      "ok": true,
      "work": 13179
    },
    {
      "certificate_hash": "sha256:aa600e58cc860228b30d1eac8e372a07f730a75a43f8808c1d1a3e509d1ec7a0",
      "challenge_id": "ac-01868",
      "length": 751,
      "ok": true,
      "work": 12501
    },
    {
      "certificate_hash": "sha256:b6c1b18b29a0a84fc1b75ecd88be8f1836c443731e68190c5104eaa634b57344",
      "challenge_id": "ac-02784",
      "length": 751,
      "ok": true,
      "work": 12748
    },
    {
      "certificate_hash": "sha256:18b765a322720d20a1920bae7d7a24b68b0525f2b09143f6492ac65ae132f887",
      "challenge_id": "ac-05322",
      "length": 751,
      "ok": true,
      "work": 13090
    },
    {
      "certificate_hash": "sha256:4345bd66fbb49f9a7abbb0805b4768d04e192119f09c12f8db3f330cc0f9ab8d",
      "challenge_id": "ac-05842",
      "length": 756,
      "ok": true,
      "work": 13558
    },
    {
      "certificate_hash": "sha256:11251c86f2d2eef55a483e471720ec589b4e62bf27972a1de847a295aa2e0e99",
      "challenge_id": "ac-07890",
      "length": 756,
      "ok": true,
      "work": 12063
    },
    {
      "certificate_hash": "sha256:d069e7d93678a685c50980fabbb3204760bb19b9fe947e41396d59fd24deddbe",
      "challenge_id": "ac-07917",
      "length": 756,
      "ok": true,
      "work": 13882
    },
    {
      "certificate_hash": "sha256:f5b29a9260cd013c6e1dd23624f96afe5fc225a96537114e91a925efaaf827d3",
      "challenge_id": "ac-07886",
      "length": 758,
      "ok": true,
      "work": 13182
    },
    {
      "certificate_hash": "sha256:3e635e3ed917fedeffb8a15df48ec4f6f650f8930e44d989945dc5ef2e6b9ae9",
      "challenge_id": "ac-08835",
      "length": 758,
      "ok": true,
      "work": 13730
    },
    {
      "certificate_hash": "sha256:4087048595a4a5a4898cbcbf06ef4961b61f9dbaa8d5fb6ff2316c4af18d17f6",
      "challenge_id": "ac-08995",
      "length": 759,
      "ok": true,
      "work": 13571
    },
    {
      "certificate_hash": "sha256:ec2c1ffbcdc0075e5c405e19697a49bbd3541baff02f136b4a6d710d146627c4",
      "challenge_id": "ac-02956",
      "length": 761,
      "ok": true,
      "work": 13566
    },
    {
      "certificate_hash": "sha256:fba2454ea665ad02fef9745320f2327ad269c902f578da058ff8fa3bd1d3e732",
      "challenge_id": "ac-07884",
      "length": 762,
      "ok": true,
      "work": 13471
    },
    {
      "certificate_hash": "sha256:70065a4ffeea94ff79c394f8ede0b5ecc35692fcba397a27120492189aa74dff",
      "challenge_id": "ac-04230",
      "length": 763,
      "ok": true,
      "work": 14004
    },
    {
      "certificate_hash": "sha256:5694eda16d4bbf4891cc7b579c4ba439ce319e4c7fab852ea531b103baeee3c7",
      "challenge_id": "ac-08792",
      "length": 767,
      "ok": true,
      "work": 13590
    },
    {
      "certificate_hash": "sha256:664937d19355d846355a8abc2f61e56ba6e1da9002600270d1e72aa5174d0b75",
      "challenge_id": "ac-01182",
      "length": 770,
      "ok": true,
      "work": 12646
    },
    {
      "certificate_hash": "sha256:42d94dd8c887e024350e7f55141ba53f97e621ab049e8c735a02eae3534b6104",
      "challenge_id": "ac-04496",
      "length": 772,
      "ok": true,
      "work": 13616
    },
    {
      "certificate_hash": "sha256:e70be72f4df3a26e6c5f3ddda13a0a285cd7d9ea3c2bd1edaa9c9fbd29096b0a",
      "challenge_id": "ac-04839",
      "length": 774,
      "ok": true,
      "work": 12732
    },
    {
      "certificate_hash": "sha256:bc2ce36736f137cd3254bff2976c0860320838c1133ba81bd3740896200f58a2",
      "challenge_id": "ac-07027",
      "length": 775,
      "ok": true,
      "work": 15385
    },
    {
      "certificate_hash": "sha256:71430d13444cef87caa10214b70b95639f34ce84112ddd50ffea6a47b1119241",
      "challenge_id": "ac-02127",
      "length": 777,
      "ok": true,
      "work": 13383
    },
    {
      "certificate_hash": "sha256:153fc091a1702a3b0901dd1600281ddcce3f24762ef032265c32411b2870371d",
      "challenge_id": "ac-01912",
      "length": 779,
      "ok": true,
      "work": 14155
    },
    {
      "certificate_hash": "sha256:e663cc5c5c4b4a88219b5d61f08d4e89db79277bfef0c7e6c10f7e5c38893382",
      "challenge_id": "ac-03178",
      "length": 782,
      "ok": true,
      "work": 12453
    },
    {
      "certificate_hash": "sha256:143d736a26f8b064c41cb445eccc5caf6be8eedd6e8f57e95abacb12cbf7b0d6",
      "challenge_id": "ac-04747",
      "length": 785,
      "ok": true,
      "work": 12476
    },
    {
      "certificate_hash": "sha256:31e5340f906e3656075fedfd89d4ea27d9608407386c07bd7e6c5c6b06513adf",
      "challenge_id": "ac-00389",
      "length": 788,
      "ok": true,
      "work": 12910
    },
    {
      "certificate_hash": "sha256:761de816d1db8410061b63d3e46f6dbaa547fc345825544c4cb4d69ed5289c59",
      "challenge_id": "ac-00666",
      "length": 791,
      "ok": true,
      "work": 14091
    },
    {
      "certificate_hash": "sha256:21de8c05eeba9195c097b6d2ed9d50f3e39cd8d8289c4ecce1fbf2eff9adadae",
      "challenge_id": "ac-04912",
      "length": 794,
      "ok": true,
      "work": 16796
    },
    {
      "certificate_hash": "sha256:bd768a2f17f2027f73fe148d9cff56c0eb29149bc77b558bd074f3937b7284ac",
      "challenge_id": "ac-00581",
      "length": 795,
      "ok": true,
      "work": 13849
    },
    {
      "certificate_hash": "sha256:387306a61896e55e713448bbde6fb077053fb5dc4367772cf74d270ea2e65fca",
      "challenge_id": "ac-05435",
      "length": 797,
      "ok": true,
      "work": 13408
    },
    {
      "certificate_hash": "sha256:c36fa7969f98d07ce27a0d7784ef730c7a7e1813697eb191dee35e875930687b",
      "challenge_id": "ac-00946",
      "length": 798,
      "ok": true,
      "work": 13473
    },
    {
      "certificate_hash": "sha256:0f09f8c75d94f7d6629bee3d195375758724cd9beae675832c4a341d762c5946",
      "challenge_id": "ac-05071",
      "length": 799,
      "ok": true,
      "work": 12828
    },
    {
      "certificate_hash": "sha256:de9b176e7d28dd9c8b17903f9182c2785408ac501e202c7dd0c64556cd1cf32e",
      "challenge_id": "ac-05540",
      "length": 799,
      "ok": true,
      "work": 16205
    },
    {
      "certificate_hash": "sha256:09675e26c421e722c3dca6506254d28ee72debc733fad0142239bad983bf5764",
      "challenge_id": "ac-06392",
      "length": 801,
      "ok": true,
      "work": 14710
    },
    {
      "certificate_hash": "sha256:dc6efd51bfdd123aae56d2c315926b45f972ba8f75991ab5615b31df6d7353f3",
      "challenge_id": "ac-07325",
      "length": 801,
      "ok": true,
      "work": 13676
    },
    {
      "certificate_hash": "sha256:8274f69c8dce8f075528c27f702d26bd4421189b318fb8235a6820a5cd8b54fa",
      "challenge_id": "ac-03187",
      "length": 803,
      "ok": true,
      "work": 15971
    },
    {
      "certificate_hash": "sha256:d2ce7955aa8299b685daeb359247f45ee4c373c1db3c7021613d5cec4b81e24a",
      "challenge_id": "ac-06904",
      "length": 804,
      "ok": true,
      "work": 13993
    },
    {
      "certificate_hash": "sha256:5ed00e88420ac55931f9caa5fe9687187f6eba7d7d89e3dddb4801e2f82601ba",
      "challenge_id": "ac-04270",
      "length": 805,
      "ok": true,
      "work": 14507
    },
    {
      "certificate_hash": "sha256:64c618efb5ea9429746f4f7be9e2afd8242bf63c10e45389ea5e51258adc1260",
      "challenge_id": "ac-09998",
      "length": 806,
      "ok": true,
      "work": 12895
    },
    {
      "certificate_hash": "sha256:1e6946665b511a5f3594dedf48bd7dcad5258e87943b20c249cd76e205803936",
      "challenge_id": "ac-05110",
      "length": 807,
      "ok": true,
      "work": 13004
    },
    {
      "certificate_hash": "sha256:fe9be6793fc47d637d5ba05b91542770662ba303afc96e392cafaa094f7b4e3d",
      "challenge_id": "ac-00572",
      "length": 811,
      "ok": true,
      "work": 14451
    },
    {
      "certificate_hash": "sha256:1990828d11db13af2d15df60889a912d3aa3a57c43d359c4fa35e100ac81bd9a",
      "challenge_id": "ac-00534",
      "length": 814,
      "ok": true,
      "work": 14152
    },
    {
      "certificate_hash": "sha256:fba39208f1378cea144a5ab98d7400dd30e283d311aec8f05a8abf8db4ab0e6f",
      "challenge_id": "ac-06161",
      "length": 814,
      "ok": true,
      "work": 14005
    },
    {
      "certificate_hash": "sha256:e4e97a4045e2c6b58de5ce738a69d96899689512afb1dab1d35022fdd38fcc6b",
      "challenge_id": "ac-05759",
      "length": 815,
      "ok": true,
      "work": 13341
    },
    {
      "certificate_hash": "sha256:13aaac8207f2b17b2d2998bdc79b59672b2b012997e88d7de724318970ee5d51",
      "challenge_id": "ac-09862",
      "length": 815,
      "ok": true,
      "work": 13729
    },
    {
      "certificate_hash": "sha256:90b20f5e57f2fece739a369abae26e5ef6920767dd77aaa0e915451a75755a3c",
      "challenge_id": "ac-08031",
      "length": 816,
      "ok": true,
      "work": 16045
    },
    {
      "certificate_hash": "sha256:5b0203a1e458bf9ff266f623e482f85f4d901d23b8d06046a345f0f8a1afc2b1",
      "challenge_id": "ac-00525",
      "length": 817,
      "ok": true,
      "work": 17235
    },
    {
      "certificate_hash": "sha256:01697d0ee2f8a597e048fe725e98715f534f8492abf4c018de1e6be96c862035",
      "challenge_id": "ac-06261",
      "length": 818,
      "ok": true,
      "work": 13408
    },
    {
      "certificate_hash": "sha256:cae0f366159b415379e361ccc480c82fc0dc8a7de9833371186eaf2f53c36a04",
      "challenge_id": "ac-01276",
      "length": 825,
      "ok": true,
      "work": 13109
    },
    {
      "certificate_hash": "sha256:8615259e9ad225eb13f0b2945598ffb158cfc0e384451f67acdf52d35d132f69",
      "challenge_id": "ac-07456",
      "length": 825,
      "ok": true,
      "work": 14617
    },
    {
      "certificate_hash": "sha256:389670549c92ee2d2e29ad8fc802d555a456b7b4f9d257a6deb692ecbb04c46f",
      "challenge_id": "ac-00023",
      "length": 826,
      "ok": true,
      "work": 13961
    },
    {
      "certificate_hash": "sha256:253a9fff3a60da9728cbf689a0822bf8c0c0a633cea1ab963d60c0097de50034",
      "challenge_id": "ac-06646",
      "length": 826,
      "ok": true,
      "work": 14199
    },
    {
      "certificate_hash": "sha256:96083e9c287a25cab7bd3125daea78bfb8ad6bcc7c4eb79f4d5314427f8ef0de",
      "challenge_id": "ac-05773",
      "length": 828,
      "ok": true,
      "work": 14212
    },
    {
      "certificate_hash": "sha256:44a8d7b0895f944727f63da467305352f38f37c50aa27956200bb6b6486b2233",
      "challenge_id": "ac-00281",
      "length": 833,
      "ok": true,
      "work": 14974
    },
    {
      "certificate_hash": "sha256:d5e655c5ed9a7c12a66ebfbd6c7fda6992a1784bed635b248148551dfa3d3169",
      "challenge_id": "ac-01867",
      "length": 834,
      "ok": true,
      "work": 13617
    },
    {
      "certificate_hash": "sha256:7bb39d2116345b67b6643d74e2562d89d67430149521b4cafc64cebf88e45dd6",
      "challenge_id": "ac-01193",
      "length": 835,
      "ok": true,
      "work": 14365
    },
    {
      "certificate_hash": "sha256:4ef7319e2609e0f33c39d8abe304a59f86c21356e75b333896df7733ef788b8a",
      "challenge_id": "ac-09874",
      "length": 836,
      "ok": true,
      "work": 13590
    },
    {
      "certificate_hash": "sha256:12a5521be4b006d5a270034547ab2b5f8a5c4f455fb74ef1dddffeac333901b2",
      "challenge_id": "ac-01436",
      "length": 837,
      "ok": true,
      "work": 14747
    },
    {
      "certificate_hash": "sha256:5b587eb52a676f4dbc54d71a120d8476f76c6b0da65fc227188075778d6faa08",
      "challenge_id": "ac-03068",
      "length": 837,
      "ok": true,
      "work": 13897
    },
    {
      "certificate_hash": "sha256:f4200872efc6a7668abb8f9636b4d87189aa9f5206f28ee18c4ae0a6fad7a9b3",
      "challenge_id": "ac-08687",
      "length": 838,
      "ok": true,
      "work": 15143
    },
    {
      "certificate_hash": "sha256:967b1dfaf0bcb082779b3acfc4ec6824b3f59fddd61b08a64e592522262e92ce",
      "challenge_id": "ac-06772",
      "length": 839,
      "ok": true,
      "work": 13635
    },
    {
      "certificate_hash": "sha256:fa115cb1e911aa8e3b21c9bef71e138ed88a92744feb334d5113b0a9e3318740",
      "challenge_id": "ac-07737",
      "length": 840,
      "ok": true,
      "work": 15174
    },
    {
      "certificate_hash": "sha256:50d542f7855bc22f2ad38334ee5e38c7f8a42ffd87304db0cdc4b92f60d1ce4e",
      "challenge_id": "ac-01978",
      "length": 845,
      "ok": true,
      "work": 15510
    },
    {
      "certificate_hash": "sha256:3953f452400bb2547118a118853a7d31dc8e5f1e6d7b8a62064e5effd492ee3d",
      "challenge_id": "ac-08366",
      "length": 845,
      "ok": true,
      "work": 16017
    },
    {
      "certificate_hash": "sha256:b033882959168cdb9394270d8312c7118a2e6e36b4f9c532dd487d842fe08fd0",
      "challenge_id": "ac-09489",
      "length": 846,
      "ok": true,
      "work": 14203
    },
    {
      "certificate_hash": "sha256:de2fe90aae1a3c2eaed2de2c967063a8510b3f8fd31418721801d62deb79a345",
      "challenge_id": "ac-06391",
      "length": 848,
      "ok": true,
      "work": 14437
    },
    {
      "certificate_hash": "sha256:935d2b4dfa3dbaff07421d2ffa018d4af5cbcd3ff29d7c923516b004f1fdc00c",
      "challenge_id": "ac-00559",
      "length": 850,
      "ok": true,
      "work": 14697
    },
    {
      "certificate_hash": "sha256:765eb72a03bc0f7137cb1bbce41e31a23a589269c593d1adf4f3f70060e4b289",
      "challenge_id": "ac-08496",
      "length": 851,
      "ok": true,
      "work": 14733
    },
    {
      "certificate_hash": "sha256:7d1366f2aa1896635fbc25bb59271bebd97967e4df6bf885966a03ceb27b34ef",
      "challenge_id": "ac-03288",
      "length": 852,
      "ok": true,
      "work": 16826
    },
    {
      "certificate_hash": "sha256:1fe16a15422cce9137e4707ea0af1a4c9e946b3cd8317792b409de951f2aa4fb",
      "challenge_id": "ac-08703",
      "length": 852,
      "ok": true,
      "work": 14177
    },
    {
      "certificate_hash": "sha256:cd67dc03bd7063ac47fd319725ad0f6874721d120719664a04a9256ec254e0ec",
      "challenge_id": "ac-07801",
      "length": 854,
      "ok": true,
      "work": 14937
    },
    {
      "certificate_hash": "sha256:86e2ef73e4e13d7c82e3ab681e6aa533ff743fe40d7796a75b014efbd757a5c5",
      "challenge_id": "ac-01011",
      "length": 855,
      "ok": true,
      "work": 14258
    },
    {
      "certificate_hash": "sha256:fed7e732f426af94471894d6df5aa7f8b66f33aac73455b963bea205ed39e480",
      "challenge_id": "ac-09233",
      "length": 855,
      "ok": true,
      "work": 15309
    },
    {
      "certificate_hash": "sha256:03d08f60dc2e5b460389a877db0c82b442d190fbf3ecb26ad1e2c2e1820d6593",
      "challenge_id": "ac-05889",
      "length": 859,
      "ok": true,
      "work": 14191
    },
    {
      "certificate_hash": "sha256:83d52ec9416555c5d30e239a665f296a8d32be8b0b5b89e16839a32dda208bb1",
      "challenge_id": "ac-07900",
      "length": 860,
      "ok": true,
      "work": 15297
    },
    {
      "certificate_hash": "sha256:fc3fa02a8c7442a9d8291d188a11c2ffee2b301a7e5e8bfab4cf7f836715e3c1",
      "challenge_id": "ac-06881",
      "length": 861,
      "ok": true,
      "work": 15483
    },
    {
      "certificate_hash": "sha256:bb654ab600ba372425f9f27be1fc7456527cd18cd02af6bc1315ca174d08021b",
      "challenge_id": "ac-03402",
      "length": 863,
      "ok": true,
      "work": 14218
    },
    {
      "certificate_hash": "sha256:340b919780e0c925fa14b061b29f5a6046d7ddc7331cfdfda63fefd173b0be39",
      "challenge_id": "ac-06818",
      "length": 863,
      "ok": true,
      "work": 14222
    },
    {
      "certificate_hash": "sha256:41ad93c8fe169ced036c9e58f2a9b03bacf638730b7b21ec84223852cb417d16",
      "challenge_id": "ac-05414",
      "length": 864,
      "ok": true,
      "work": 14751
    },
    {
      "certificate_hash": "sha256:e0a1388cfd3268960abba91ca52aa75661629b8fcc189a494fe99b005d6a3e6f",
      "challenge_id": "ac-02026",
      "length": 865,
      "ok": true,
      "work": 15046
    },
    {
      "certificate_hash": "sha256:719e0d8d11514a8919f036d38215d9a2a2672c4e2ea2caa710af715b6e925990",
      "challenge_id": "ac-05143",
      "length": 865,
      "ok": true,
      "work": 15686
    },
    {
      "certificate_hash": "sha256:a6c13ac729443658eb1e7a693f81565fcbaacf53af82848b544ea46ea56bb8ff",
      "challenge_id": "ac-02109",
      "length": 867,
      "ok": true,
      "work": 17276
    },
    {
      "certificate_hash": "sha256:3db8546fec0b64c45272e66c02a639d42ca88bac12441feff8b0487afaa30c77",
      "challenge_id": "ac-05991",
      "length": 867,
      "ok": true,
      "work": 15594
    },
    {
      "certificate_hash": "sha256:bf7ca340d26dc8e14672cb86b5f4f342d97b31bdab6e74f3db954e0e9c1875a9",
      "challenge_id": "ac-08623",
      "length": 867,
      "ok": true,
      "work": 21591
    },
    {
      "certificate_hash": "sha256:5c45fe1f3c5edd5c0d1c2ed9787503c7a6c9d53cc7fbc4e73ffe1c1c705f133a",
      "challenge_id": "ac-03561",
      "length": 868,
      "ok": true,
      "work": 14555
    },
    {
      "certificate_hash": "sha256:a6bc15322010fb57d7a3e627259234ac447b02e9f40561cbbc60d1b349effae1",
      "challenge_id": "ac-06464",
      "length": 868,
      "ok": true,
      "work": 14026
    },
    {
      "certificate_hash": "sha256:7462831e9a219a2d8dca84413e4090836c8356c87961f68fd4e3dc8221827bf8",
      "challenge_id": "ac-07466",
      "length": 868,
      "ok": true,
      "work": 14417
    },
    {
      "certificate_hash": "sha256:ec76475de5d0f00cb3e0a411cd0531472c58c6ba63bfb7cb22c01e3cc615eaae",
      "challenge_id": "ac-05222",
      "length": 871,
      "ok": true,
      "work": 17944
    },
    {
      "certificate_hash": "sha256:12f9cfa683f2e5b530b87e6f3db62a596e700dce09cf8cab7212ee02dd463938",
      "challenge_id": "ac-09121",
      "length": 871,
      "ok": true,
      "work": 16089
    },
    {
      "certificate_hash": "sha256:55de68b3a6b224ccfa3adaa8f2ca492425abe8a238eafbecd705542c7eddddbb",
      "challenge_id": "ac-04520",
      "length": 873,
      "ok": true,
      "work": 17765
    },
    {
      "certificate_hash": "sha256:bb41830e97b790d0e357f8c17dbdb417c422eab03f5c1c53850b55cf5ca7aba9",
      "challenge_id": "ac-03015",
      "length": 877,
      "ok": true,
      "work": 14363
    },
    {
      "certificate_hash": "sha256:ba10e55fb595502f19232692b74d91843dee353ed0bd28ef9384a5c8337e379e",
      "challenge_id": "ac-03862",
      "length": 880,
      "ok": true,
      "work": 17707
    },
    {
      "certificate_hash": "sha256:9cc8f87cdba7aa3dffbd5e715d8713cfaada591eb76e8c179780b03553866fbe",
      "challenge_id": "ac-02812",
      "length": 881,
      "ok": true,
      "work": 14153
    },
    {
      "certificate_hash": "sha256:e58c1f2ea9be6b2ed8d2756b32f166e81de265e767bdf00a13132ab440994615",
      "challenge_id": "ac-05606",
      "length": 881,
      "ok": true,
      "work": 15383
    },
    {
      "certificate_hash": "sha256:7718588fd7330548cd8201ec6a67516431546f16cedacb837cec871239a67e5a",
      "challenge_id": "ac-09853",
      "length": 881,
      "ok": true,
      "work": 16186
    },
    {
      "certificate_hash": "sha256:c0ee41412b7888240287555b5654235175b05dd1c22d9d8d7f25c701f418c938",
      "challenge_id": "ac-04832",
      "length": 884,
      "ok": true,
      "work": 15538
    },
    {
      "certificate_hash": "sha256:ac354639ce6961daa4ce671dff185413700a7357772a4ffd61aff0be6736cb82",
      "challenge_id": "ac-07186",
      "length": 884,
      "ok": true,
      "work": 15138
    },
    {
      "certificate_hash": "sha256:4ff5055bded22c5580810ebba9cd1548073e969374d242bda3c6b2876e6267db",
      "challenge_id": "ac-07354",
      "length": 886,
      "ok": true,
      "work": 16279
    },
    {
      "certificate_hash": "sha256:03218c9d31c1a087772609071264c74b22cddf431d7d46c18aa29a0c390c539a",
      "challenge_id": "ac-07975",
      "length": 886,
      "ok": true,
      "work": 16105
    },
    {
      "certificate_hash": "sha256:75a2447e45d103b3862da1127ec78c71b669666d7a10f0958ba0c9e8f10ec975",
      "challenge_id": "ac-02943",
      "length": 888,
      "ok": true,
      "work": 14414
    },
    {
      "certificate_hash": "sha256:8896ece0d29dfccdf44f9d7460d56b909dc8ceb23b2064e7475f720c561b30e1",
      "challenge_id": "ac-01965",
      "length": 889,
      "ok": true,
      "work": 16058
    },
    {
      "certificate_hash": "sha256:d619adc321cdd0cce029589aeffc4e9c56f73b801d968052795af8b240aa2ddd",
      "challenge_id": "ac-01810",
      "length": 890,
      "ok": true,
      "work": 15716
    },
    {
      "certificate_hash": "sha256:96267e915587931741377445e225c70a0f05876f0e7b07ad978166cbff1227c4",
      "challenge_id": "ac-10112",
      "length": 890,
      "ok": true,
      "work": 16301
    },
    {
      "certificate_hash": "sha256:072a068be94f97d0974105c6861347504e7d96ae7e7339efb9f3af81bf0f7363",
      "challenge_id": "ac-02338",
      "length": 892,
      "ok": true,
      "work": 16253
    },
    {
      "certificate_hash": "sha256:5c547b94bdeab9b5fa50f92820fb7a79f156ce4b31e02fa702019a3494d6f754",
      "challenge_id": "ac-07162",
      "length": 894,
      "ok": true,
      "work": 14646
    },
    {
      "certificate_hash": "sha256:01e01f7ae418af9ef9c0ba3c4e8eb6c9a1fde47c73fda054defe2b7b09d1e56b",
      "challenge_id": "ac-02213",
      "length": 895,
      "ok": true,
      "work": 16568
    },
    {
      "certificate_hash": "sha256:dfceb946189ff4aeee3ba4bc730dad75ae03942376a303a95b445b8a50c4f493",
      "challenge_id": "ac-01251",
      "length": 897,
      "ok": true,
      "work": 16527
    },
    {
      "certificate_hash": "sha256:a353059208eb14c989e02d670d932b0d62e85e583b1c3c535fa40ad216533561",
      "challenge_id": "ac-07295",
      "length": 901,
      "ok": true,
      "work": 18121
    },
    {
      "certificate_hash": "sha256:3df9295cb798bd611284cc8e3f84d21e5ace97eb76d68ffad9f42fb0b47df855",
      "challenge_id": "ac-01318",
      "length": 907,
      "ok": true,
      "work": 16249
    },
    {
      "certificate_hash": "sha256:523c0482af3d0c34bc155707f862d080d198d5e5ba14b857a72af14f5be815a2",
      "challenge_id": "ac-01392",
      "length": 908,
      "ok": true,
      "work": 15680
    },
    {
      "certificate_hash": "sha256:29717d6c8412d5d03897d76e941b51124ea0c2a7bca799f5fe5c10fd0b218f2f",
      "challenge_id": "ac-09883",
      "length": 908,
      "ok": true,
      "work": 22612
    },
    {
      "certificate_hash": "sha256:e6b13cbb64b668fc0a8bac19e7f4b9cc8ea91ea419afe470e7e4a33dad1f54bf",
      "challenge_id": "ac-00049",
      "length": 909,
      "ok": true,
      "work": 14956
    },
    {
      "certificate_hash": "sha256:69ad4b81cfef363706228d226c0ebc9a50992d0b521e7d4d28053089717782d5",
      "challenge_id": "ac-00282",
      "length": 910,
      "ok": true,
      "work": 17468
    },
    {
      "certificate_hash": "sha256:6a08214f2f015ce95253cb1cb8bc664ed40ed83b6a438607563d6d4cc9f81910",
      "challenge_id": "ac-06048",
      "length": 911,
      "ok": true,
      "work": 16892
    },
    {
      "certificate_hash": "sha256:46f26e3ac9b079e8d74aa68160bd8c7dbaf46e1c6e6830ebcece8c16e2150f98",
      "challenge_id": "ac-02220",
      "length": 912,
      "ok": true,
      "work": 16152
    },
    {
      "certificate_hash": "sha256:341439510c30afd16fa8429cc3faa600aa668c20b4b34fafb11816f520c4c1b8",
      "challenge_id": "ac-06762",
      "length": 916,
      "ok": true,
      "work": 15069
    },
    {
      "certificate_hash": "sha256:5e665591ce968c2e847f89247e5e2c4bbfd89409ec91fe845b354de6434c9f38",
      "challenge_id": "ac-04749",
      "length": 918,
      "ok": true,
      "work": 15084
    },
    {
      "certificate_hash": "sha256:5fc278aaaedddddb1e95abca2ccb706a9ebd1df8d481395b54c5c5946597f231",
      "challenge_id": "ac-06901",
      "length": 921,
      "ok": true,
      "work": 14977
    },
    {
      "certificate_hash": "sha256:ba05b85e9730dca3f81c08fda91a050840848825f192ecead71bc224878d5d7c",
      "challenge_id": "ac-01970",
      "length": 923,
      "ok": true,
      "work": 16019
    },
    {
      "certificate_hash": "sha256:7ad71f8add1fae20f53b6e02560be46452058963ad117fc9acf03c6d0fe76f37",
      "challenge_id": "ac-04669",
      "length": 923,
      "ok": true,
      "work": 16470
    },
    {
      "certificate_hash": "sha256:2bfd6a84b4413be650120bb1fd9fc3bad6d1dfc05313f476dc89b83e83068d38",
      "challenge_id": "ac-06638",
      "length": 923,
      "ok": true,
      "work": 17207
    },
    {
      "certificate_hash": "sha256:77d7742b644d595bc56f0ff3f90e67eb60aea0395c2fba9ba8de38ae40bc3938",
      "challenge_id": "ac-00232",
      "length": 925,
      "ok": true,
      "work": 15994
    },
    {
      "certificate_hash": "sha256:2ccc0c71db64de75b020c39fdc5999cbfa4ee36d301f2e847a18955a0483b71f",
      "challenge_id": "ac-03596",
      "length": 928,
      "ok": true,
      "work": 18628
    },
    {
      "certificate_hash": "sha256:c68e30295f992397f55539fa19228e0228ac2d51ee093e8b0e684f2141a03271",
      "challenge_id": "ac-02608",
      "length": 929,
      "ok": true,
      "work": 16419
    },
    {
      "certificate_hash": "sha256:979d93a091305190874522e77332f650a52dbbe2755694f152159ca97b962b5c",
      "challenge_id": "ac-00833",
      "length": 931,
      "ok": true,
      "work": 15527
    },
    {
      "certificate_hash": "sha256:053d1e30f4ec0e9d55c80c0e118e6dea11035e4376c02aaca0c8f5007d3cdc7a",
      "challenge_id": "ac-06640",
      "length": 933,
      "ok": true,
      "work": 15251
    },
    {
      "certificate_hash": "sha256:b627aff94aa098c59792a89aba39f78f6756034c8ce082071ce18d1e6e75181c",
      "challenge_id": "ac-00101",
      "length": 934,
      "ok": true,
      "work": 15654
    },
    {
      "certificate_hash": "sha256:6bdb4fd22d07e2788b32e847cfb7e487e3303f0800cc2c2143bc696f7cab7e88",
      "challenge_id": "ac-02053",
      "length": 934,
      "ok": true,
      "work": 16542
    },
    {
      "certificate_hash": "sha256:0556abf12855929378eb545f15aeb3f75b126b475c3b8e5377c8fff6271ec082",
      "challenge_id": "ac-10038",
      "length": 935,
      "ok": true,
      "work": 15957
    },
    {
      "certificate_hash": "sha256:dafb807adea9985e5a0a9d302aba851dcf4b55bf0de6545714e5856e7e0d2b7f",
      "challenge_id": "ac-04816",
      "length": 936,
      "ok": true,
      "work": 15105
    },
    {
      "certificate_hash": "sha256:8bf2ffe9fe243b6285642d7fc1d2f5befef37c09a38f90adf7c5bc89d2cffc4b",
      "challenge_id": "ac-03474",
      "length": 938,
      "ok": true,
      "work": 16775
    },
    {
      "certificate_hash": "sha256:d0609fdb73e589faf708a421c5538646d972f4c49cdf923a3b797c6d99fac008",
      "challenge_id": "ac-00483",
      "length": 939,
      "ok": true,
      "work": 17288
    },
    {
      "certificate_hash": "sha256:78939ae0c3686065873a21a5d1939d9731b9cf723f041fb458f7d98a1bdc02cf",
      "challenge_id": "ac-05197",
      "length": 940,
      "ok": true,
      "work": 16755
    },
    {
      "certificate_hash": "sha256:863a6b4d5d5c402bed52c8da1b5fe7d2e39c5b9a85155a1e839e22f80ef00ca3",
      "challenge_id": "ac-04263",
      "length": 942,
      "ok": true,
      "work": 17817
    },
    {
      "certificate_hash": "sha256:14db3611443f876600dcf11d92c0fec33fc4970690b0e5c8c3553ec52b90b623",
      "challenge_id": "ac-02147",
      "length": 945,
      "ok": true,
      "work": 16088
    },
    {
      "certificate_hash": "sha256:4367bb564930fe4ef0b25397fb71b974d1c8f1d9c5010d3712b38142613bb9b4",
      "challenge_id": "ac-08638",
      "length": 946,
      "ok": true,
      "work": 17333
    },
    {
      "certificate_hash": "sha256:8b27f2190fd24e7b78e479beaafa364193a7d84ee5e0d4fbce5531141c520c88",
      "challenge_id": "ac-00121",
      "length": 947,
      "ok": true,
      "work": 15969
    },
    {
      "certificate_hash": "sha256:1295613822d344443dd6eaf95d6ebaf16856f8721501c0b5aef4f488ba9166cb",
      "challenge_id": "ac-08510",
      "length": 947,
      "ok": true,
      "work": 15537
    },
    {
      "certificate_hash": "sha256:37ed6ecbcebf6719f416007ca923a9c237c20bea9a6bd4e5ed2c7806cc282f77",
      "challenge_id": "ac-01744",
      "length": 949,
      "ok": true,
      "work": 17950
    },
    {
      "certificate_hash": "sha256:ee6d6fa8be97044d7b3addd19adeb3718bbc2713dbe53e23e63fda59d1a5ec16",
      "challenge_id": "ac-08900",
      "length": 954,
      "ok": true,
      "work": 17182
    },
    {
      "certificate_hash": "sha256:84e46c01b39ed98d48cac3bb24aa0acb3c7eba5a447a2990c72258733431e22b",
      "challenge_id": "ac-09168",
      "length": 956,
      "ok": true,
      "work": 16147
    },
    {
      "certificate_hash": "sha256:9cdd9a875c73cc49a174a865ba3786597ed34d3e93f6c67798869ab28344cc77",
      "challenge_id": "ac-00623",
      "length": 966,
      "ok": true,
      "work": 16065
    },
    {
      "certificate_hash": "sha256:430215c12a2dec6df752ae173c2778ab5fecb217f28c1f0ebf7a199821b81a8f",
      "challenge_id": "ac-05613",
      "length": 966,
      "ok": true,
      "work": 16090
    },
    {
      "certificate_hash": "sha256:b399c77e56d9788bbd940c793aeaac198af4b59e14b865c45242bb93b23856fd",
      "challenge_id": "ac-05310",
      "length": 969,
      "ok": true,
      "work": 20291
    },
    {
      "certificate_hash": "sha256:c7ab88acc14ec9cd40334e745795cc8f8f2f8142267d953356a6d20a7b235212",
      "challenge_id": "ac-04494",
      "length": 970,
      "ok": true,
      "work": 17702
    },
    {
      "certificate_hash": "sha256:5dc242d5928cc70ce065b4b12a3dc62fd0c59c5989a37f3ac62c26206de9b65f",
      "challenge_id": "ac-09709",
      "length": 971,
      "ok": true,
      "work": 24039
    },
    {
      "certificate_hash": "sha256:7dc85924cad4724067447add9360150304feb0a5167f7edeb649fe4cfe240648",
      "challenge_id": "ac-05434",
      "length": 975,
      "ok": true,
      "work": 15946
    },
    {
      "certificate_hash": "sha256:19c5e94b867d0d7939202b125f633fe39f817e862d796faf42053ddeec0ec6e5",
      "challenge_id": "ac-02587",
      "length": 979,
      "ok": true,
      "work": 16744
    },
    {
      "certificate_hash": "sha256:21583d58b3f316178767e19513e44eae324cd06c4b6abc29e06093ecd441875a",
      "challenge_id": "ac-02169",
      "length": 981,
      "ok": true,
      "work": 17929
    },
    {
      "certificate_hash": "sha256:437fe63206c9affe66f84fa15d3aad363d777b22f1ac5b9a3b3bbd8acaf42d08",
      "challenge_id": "ac-01623",
      "length": 982,
      "ok": true,
      "work": 17636
    },
    {
      "certificate_hash": "sha256:46f9c36cc3456669a4655c1cbffddfb1d4c4a50db0ea478e994e9946668a0ac5",
      "challenge_id": "ac-09342",
      "length": 984,
      "ok": true,
      "work": 16529
    },
    {
      "certificate_hash": "sha256:e24ce44bb7f54752f20ea7d50f1f8f72ad2f06202ab42f365a0c22d6af2f4d65",
      "challenge_id": "ac-09550",
      "length": 984,
      "ok": true,
      "work": 16256
    },
    {
      "certificate_hash": "sha256:8190cdc9d35d42934ceac0167a0cc1014de648e2f5817a2c05a3101069b57c07",
      "challenge_id": "ac-00908",
      "length": 987,
      "ok": true,
      "work": 17342
    },
    {
      "certificate_hash": "sha256:5f3f2b6fa2b6bdc3a50f9fd6a26bc2cf584e5cf6aa87dda4cb21fc019b5f43e9",
      "challenge_id": "ac-05869",
      "length": 988,
      "ok": true,
      "work": 17414
    },
    {
      "certificate_hash": "sha256:3a9b4cdc4d3aa4f709b901476407c231368dd9348c0d102a647c79537acfed05",
      "challenge_id": "ac-02704",
      "length": 989,
      "ok": true,
      "work": 17373
    },
    {
      "certificate_hash": "sha256:19a770b4150a141c478f946bf6a270ca8f17301a060dfdd4119ea52e6d308299",
      "challenge_id": "ac-03926",
      "length": 992,
      "ok": true,
      "work": 24930
    },
    {
      "certificate_hash": "sha256:890d603365955442d22ffae02b4db42d57f11aa4f17e35fc77e0a2f0e27f67c0",
      "challenge_id": "ac-05942",
      "length": 993,
      "ok": true,
      "work": 18736
    },
    {
      "certificate_hash": "sha256:efafe7989ba22499eea92999672e5d39b306076eb1a2e551b240f2f77c703816",
      "challenge_id": "ac-08788",
      "length": 995,
      "ok": true,
      "work": 18218
    },
    {
      "certificate_hash": "sha256:bb189b26fd7d4fabbce385667a14795c607b64c91e23083f0811f178aec62b4b",
      "challenge_id": "ac-06814",
      "length": 997,
      "ok": true,
      "work": 16265
    },
    {
      "certificate_hash": "sha256:eaabef6058b4f613d79a08bd1baea16e06e4128a972b4bfd7721adf3d66d99e5",
      "challenge_id": "ac-01907",
      "length": 1000,
      "ok": true,
      "work": 17527
    },
    {
      "certificate_hash": "sha256:26f51dde386f6008fee8a3150ecc23fa3e380d1cda42406469ade04b7e1fbece",
      "challenge_id": "ac-07264",
      "length": 1000,
      "ok": true,
      "work": 30515
    },
    {
      "certificate_hash": "sha256:5364e5004a548b563b545acc9270835666082187cd4c38a71d9eb03a06546d9e",
      "challenge_id": "ac-10106",
      "length": 1000,
      "ok": true,
      "work": 17389
    },
    {
      "certificate_hash": "sha256:ed3d3046b3ae24aef30930dea977859942c8c0db30bc9a2fa04e76d333f49f88",
      "challenge_id": "ac-06139",
      "length": 1002,
      "ok": true,
      "work": 17094
    },
    {
      "certificate_hash": "sha256:d12ae821466e028804231da0b8b5368d84c8331ac6821fcac86e91706ec919cb",
      "challenge_id": "ac-07705",
      "length": 1002,
      "ok": true,
      "work": 16764
    },
    {
      "certificate_hash": "sha256:159144e85936eeac82766a5260f742212203b0167abfea71125b94a04a091a07",
      "challenge_id": "ac-05697",
      "length": 1005,
      "ok": true,
      "work": 16428
    },
    {
      "certificate_hash": "sha256:cb5a6f81790e527c73bbe147bcad5e44251b48309089a98ab88458a86c84cb44",
      "challenge_id": "ac-07731",
      "length": 1010,
      "ok": true,
      "work": 19137
    },
    {
      "certificate_hash": "sha256:7bd16eb815bcbacbbe8c253e303fa24b6485b645ece2a0e737c9ed55b8667eda",
      "challenge_id": "ac-03781",
      "length": 1011,
      "ok": true,
      "work": 18615
    },
    {
      "certificate_hash": "sha256:1e78f9da14b60e21bf8926c12503ff0c87c7cc0d6bb10fc50d55048c0a0d148b",
      "challenge_id": "ac-10007",
      "length": 1011,
      "ok": true,
      "work": 17345
    },
    {
      "certificate_hash": "sha256:19cb450d6e40ff2120e3ee0882a319b8da157811a1e8d3406e6a690ba9bf8033",
      "challenge_id": "ac-06908",
      "length": 1012,
      "ok": true,
      "work": 17938
    },
    {
      "certificate_hash": "sha256:6652568db27f6ac4480089ed912e4b5a12433beeb8e87defa44a2ae9c264fc22",
      "challenge_id": "ac-07504",
      "length": 1014,
      "ok": true,
      "work": 17229
    },
    {
      "certificate_hash": "sha256:b38ad5b1f9387cd85b09049e21fc2ac7cc1c11fc20988d55623f6c21bfa098d2",
      "challenge_id": "ac-03790",
      "length": 1016,
      "ok": true,
      "work": 17027
    },
    {
      "certificate_hash": "sha256:a0f65291def718122f9f2fa961f903ca09598a6847db02f74da045c3d75bcf4a",
      "challenge_id": "ac-00879",
      "length": 1029,
      "ok": true,
      "work": 18672
    },
    {
      "certificate_hash": "sha256:8f2fff334af94aa6ef15da1b0a787ffe9930af865ca35e874921668261833294",
      "challenge_id": "ac-04644",
      "length": 1029,
      "ok": true,
      "work": 23359
    },
    {
      "certificate_hash": "sha256:3a4f7a1e9fc3220b613f17891f768b2189fe9194e24decf415a18bcc07ebc8e6",
      "challenge_id": "ac-04966",
      "length": 1029,
      "ok": true,
      "work": 16915
    },
    {
      "certificate_hash": "sha256:4ce1aeb13f2ddfcba23e6f9d6a0b718f478a2cc9f08864e0abab18460ef6ca18",
      "challenge_id": "ac-06296",
      "length": 1030,
      "ok": true,
      "work": 17224
    },
    {
      "certificate_hash": "sha256:a49cd606da9e4016c0aaa275b8b44cf19c4b7f86cdc1f9b7be8992cd0acc3325",
      "challenge_id": "ac-02047",
      "length": 1032,
      "ok": true,
      "work": 17426
    },
    {
      "certificate_hash": "sha256:5ebd697dc803466681709287e21c46c38e10aa77ddc2606858b3bfae337083c6",
      "challenge_id": "ac-05382",
      "length": 1032,
      "ok": true,
      "work": 16905
    },
    {
      "certificate_hash": "sha256:5323b0516c9c3fd7d198187772e0e52ee50cdd8c08c2a6729f7fb6a89aaffad0",
      "challenge_id": "ac-10024",
      "length": 1032,
      "ok": true,
      "work": 19087
    },
    {
      "certificate_hash": "sha256:40c5d3da7c1d3ec82dbbcd5f631759478e786905c089f68b4a5c5dbb4b9917a2",
      "challenge_id": "ac-01891",
      "length": 1036,
      "ok": true,
      "work": 17800
    },
    {
      "certificate_hash": "sha256:fc7e53016b558f02688d5d0fd140cbab6c99d4602320cdadfbd51b96d6713ad3",
      "challenge_id": "ac-08063",
      "length": 1036,
      "ok": true,
      "work": 18764
    },
    {
      "certificate_hash": "sha256:48a4b2e79aa4358275f3c9f25506e387a508761143990ddde432f239024791dc",
      "challenge_id": "ac-03046",
      "length": 1037,
      "ok": true,
      "work": 20813
    },
    {
      "certificate_hash": "sha256:cefa17b52fb1d590530bc4d1726d4ee5648a4acf2761127f4dbeb88b90e91dbc",
      "challenge_id": "ac-04518",
      "length": 1042,
      "ok": true,
      "work": 17515
    },
    {
      "certificate_hash": "sha256:f9f0a2c5161e9e5997c4e155b786807d733ad20e4301920982a2d4062a2fb5c4",
      "challenge_id": "ac-07208",
      "length": 1046,
      "ok": true,
      "work": 17485
    },
    {
      "certificate_hash": "sha256:9e4e35e383aa251c1c9bbad4baf32b13fe9f25e1f1e6f0332e1f19a46975d4a5",
      "challenge_id": "ac-09794",
      "length": 1047,
      "ok": true,
      "work": 17646
    },
    {
      "certificate_hash": "sha256:759ed1cb0d8186e418ecdc44f2e359bd357fbc875716b81e3f4a4c5214f585d3",
      "challenge_id": "ac-06463",
      "length": 1048,
      "ok": true,
      "work": 17868
    },
    {
      "certificate_hash": "sha256:10751884c8b67dd65e697d8340c5346b5b175c36d890a55e61565a8076f87e7c",
      "challenge_id": "ac-07836",
      "length": 1050,
      "ok": true,
      "work": 19012
    },
    {
      "certificate_hash": "sha256:8e226db4411d53efb3b1161ba48e26a6e27f3cf1b1838fbb059895b91438bb4e",
      "challenge_id": "ac-06356",
      "length": 1053,
      "ok": true,
      "work": 19536
    },
    {
      "certificate_hash": "sha256:f7846a5814b2b40cab4ebc5f32baaa8d31489f7cd5a4a8f56395230a18d54bf7",
      "challenge_id": "ac-00226",
      "length": 1054,
      "ok": true,
      "work": 18429
    },
    {
      "certificate_hash": "sha256:d52ee38d466dddeb707e58633a21206bd9178892f729d367b743903e566fb906",
      "challenge_id": "ac-03577",
      "length": 1055,
      "ok": true,
      "work": 19856
    },
    {
      "certificate_hash": "sha256:83a214b730ab1f806f9ff476c092adacf00932c6001d4ab7b2cf37ff72592e52",
      "challenge_id": "ac-03731",
      "length": 1057,
      "ok": true,
      "work": 18906
    },
    {
      "certificate_hash": "sha256:c5ee5f8d5523ca164136cdfd5c77869730b45d381be462d1d43d045d012ea9eb",
      "challenge_id": "ac-03905",
      "length": 1057,
      "ok": true,
      "work": 18310
    },
    {
      "certificate_hash": "sha256:45a0b83e138eafc9c93a613c1eb943d774262b378ae4d2a91d3a669c6c31ac08",
      "challenge_id": "ac-06558",
      "length": 1057,
      "ok": true,
      "work": 17225
    },
    {
      "certificate_hash": "sha256:296dca9982a3d27cd997e69fe1cbd2301125cc4779d741f0117dc8d2a7b4db38",
      "challenge_id": "ac-00159",
      "length": 1058,
      "ok": true,
      "work": 18014
    },
    {
      "certificate_hash": "sha256:c99724271416a701cfacf7604e21b0535dd137ecf8f14d57154262eb8375df3a",
      "challenge_id": "ac-02770",
      "length": 1059,
      "ok": true,
      "work": 17852
    },
    {
      "certificate_hash": "sha256:096cb99ddfd8318a42bb6761fb814bb8271e514e101ad4bdcd62f5c81d203df5",
      "challenge_id": "ac-06608",
      "length": 1062,
      "ok": true,
      "work": 18777
    },
    {
      "certificate_hash": "sha256:a6bf21973399f7a92d0625240346c4092ee47219508e56a2f43a93f1cf7ae6f5",
      "challenge_id": "ac-07267",
      "length": 1063,
      "ok": true,
      "work": 17669
    },
    {
      "certificate_hash": "sha256:d4d42a5451360f6fd10479c9edecf0c3537813fe454db93fcf077a6abbb69463",
      "challenge_id": "ac-04154",
      "length": 1064,
      "ok": true,
      "work": 26399
    },
    {
      "certificate_hash": "sha256:5874912a900b0a78187fc1f4c341c7c74179616b3a846054c60f27bc19ce5b5f",
      "challenge_id": "ac-10089",
      "length": 1065,
      "ok": true,
      "work": 22416
    },
    {
      "certificate_hash": "sha256:a7ddce56c38748f591ffc621bf07411023110d63e577163537be6e1f147ee746",
      "challenge_id": "ac-04298",
      "length": 1066,
      "ok": true,
      "work": 18974
    },
    {
      "certificate_hash": "sha256:a7dfe29eafafad6267430575926c4052e92c173983659b3302bb135769ba976e",
      "challenge_id": "ac-09664",
      "length": 1071,
      "ok": true,
      "work": 17901
    },
    {
      "certificate_hash": "sha256:e9bfe8ca9915cfcaeda17cd00c2a4e4bdc90acee74f159f8136ab823ba9272a8",
      "challenge_id": "ac-00550",
      "length": 1075,
      "ok": true,
      "work": 22065
    },
    {
      "certificate_hash": "sha256:fc231e6bb8d6a4e61ffac56c6b1b8e86e18dfa6a5025435e0d7c74844977ca5e",
      "challenge_id": "ac-04030",
      "length": 1076,
      "ok": true,
      "work": 19057
    },
    {
      "certificate_hash": "sha256:fb40f0337dfe3eef290e3ea10f83ec602e985cc76bf24b93aeb0f584fff4d5b5",
      "challenge_id": "ac-00995",
      "length": 1081,
      "ok": true,
      "work": 20066
    },
    {
      "certificate_hash": "sha256:35e2fee824eefe7d21e4b18dc02e15d59b613d9ff1d64c6ca2a026d14ee48b70",
      "challenge_id": "ac-00677",
      "length": 1084,
      "ok": true,
      "work": 23266
    },
    {
      "certificate_hash": "sha256:66c6d7b5cea49a4a24f857c0a3e516ecca95c4058f55962bd8f4bc4de631b69d",
      "challenge_id": "ac-05630",
      "length": 1087,
      "ok": true,
      "work": 20100
    },
    {
      "certificate_hash": "sha256:2baa9d8baca7f09cfa4fb63f0093acd1e96144f7439d01ebd634aed4630fc205",
      "challenge_id": "ac-05530",
      "length": 1088,
      "ok": true,
      "work": 17251
    },
    {
      "certificate_hash": "sha256:772fbb87f2b39f8c10565f5c4fe5f90bd1bda8d4d34b7f5a4bb3c98e64bcc10a",
      "challenge_id": "ac-04974",
      "length": 1091,
      "ok": true,
      "work": 18760
    },
    {
      "certificate_hash": "sha256:2053c177eae993ab39570d70bbfde5020fe750c9708ef4f884946d5c86dbd357",
      "challenge_id": "ac-09254",
      "length": 1091,
      "ok": true,
      "work": 19608
    },
    {
      "certificate_hash": "sha256:83a7ff799558a8ad0fca9e64b2bb8aadf2bab3a80cfd5f398232ff02fc84a6d9",
      "challenge_id": "ac-04341",
      "length": 1092,
      "ok": true,
      "work": 19578
    },
    {
      "certificate_hash": "sha256:51eab55b49bbc87e954afba8ae8ef5565d469e3aae17798869e1fa2ccfd8bf6a",
      "challenge_id": "ac-09106",
      "length": 1093,
      "ok": true,
      "work": 20257
    },
    {
      "certificate_hash": "sha256:c678a500033e39ea0aae3b909dff2238c4d676d5d66a616faa8b501cddf81808",
      "challenge_id": "ac-01945",
      "length": 1096,
      "ok": true,
      "work": 18835
    },
    {
      "certificate_hash": "sha256:1288e9ae47926346f0c1964ee6cbe1bfca57a0b54eefeff5dd7648a8671a6fd9",
      "challenge_id": "ac-07353",
      "length": 1101,
      "ok": true,
      "work": 18705
    },
    {
      "certificate_hash": "sha256:61225bac9783ace6a038db8601d3febc807e6edac9b3da8bd3dc4459faf29b0b",
      "challenge_id": "ac-00034",
      "length": 1103,
      "ok": true,
      "work": 18298
    },
    {
      "certificate_hash": "sha256:eac6455524dd14581f40ce0fc8edb0010677283ad3117e1bc39465a494f2cb04",
      "challenge_id": "ac-09159",
      "length": 1103,
      "ok": true,
      "work": 21419
    },
    {
      "certificate_hash": "sha256:83282f008fedbcf9eb5de30e12f83d8264123f99b77218f0da8b2804166af5a3",
      "challenge_id": "ac-09927",
      "length": 1104,
      "ok": true,
      "work": 21173
    },
    {
      "certificate_hash": "sha256:7b0e95a8fcf4b34e39c859eae43232281f1936bdfd1642e79040fee535117a7e",
      "challenge_id": "ac-08728",
      "length": 1110,
      "ok": true,
      "work": 19587
    },
    {
      "certificate_hash": "sha256:4c528ec76158aa983b6aaae133c2370a47677bcdf995a785fb949bc7d883160b",
      "challenge_id": "ac-09009",
      "length": 1111,
      "ok": true,
      "work": 19851
    },
    {
      "certificate_hash": "sha256:91f0b9b424d34e5e3323c9628fceb60f18700f3131dc839849c9c1a519b4b163",
      "challenge_id": "ac-06491",
      "length": 1112,
      "ok": true,
      "work": 18333
    },
    {
      "certificate_hash": "sha256:1e2b05ed293ad97ea1192abe1ca8ff59b407a0885f93f2374267610b3255198d",
      "challenge_id": "ac-03182",
      "length": 1114,
      "ok": true,
      "work": 25827
    },
    {
      "certificate_hash": "sha256:3204d5be75d5635243915773a135b70c410edd80d78a02036cbdec8ae241d96f",
      "challenge_id": "ac-01111",
      "length": 1117,
      "ok": true,
      "work": 20685
    },
    {
      "certificate_hash": "sha256:c2085b33985298af733a9d05dbe0fe0447a315edd22cd864ce4d21d8ead8c838",
      "challenge_id": "ac-06421",
      "length": 1124,
      "ok": true,
      "work": 20635
    },
    {
      "certificate_hash": "sha256:819403c366276e0350faff12587c28545123f0cd47bd299555fcfd53d5280eec",
      "challenge_id": "ac-06823",
      "length": 1125,
      "ok": true,
      "work": 19524
    },
    {
      "certificate_hash": "sha256:b7b8478ffbc18c896d97b313182f35d3297f492265a967427620d976971950f9",
      "challenge_id": "ac-09185",
      "length": 1128,
      "ok": true,
      "work": 19337
    },
    {
      "certificate_hash": "sha256:b208dbb44ae90cc06841ae95deddd88454d2c04b3fe6742eebf67bb245ea084c",
      "challenge_id": "ac-02731",
      "length": 1130,
      "ok": true,
      "work": 20093
    },
    {
      "certificate_hash": "sha256:2c73b5bc0f496eaa6de2e66e76096c8bc3ae385dccd9e1679a7335bdf6fa7af9",
      "challenge_id": "ac-02410",
      "length": 1134,
      "ok": true,
      "work": 19370
    },
    {
      "certificate_hash": "sha256:0310e84a18451f1455af515752dda3530180ec2c3096ed385d3c5a71078dd8fc",
      "challenge_id": "ac-00267",
      "length": 1135,
      "ok": true,
      "work": 18184
    },
    {
      "certificate_hash": "sha256:69944087d95c0ca03af704b07e24a305a2355554f44a83ae8d21c3f6a9ca86d5",
      "challenge_id": "ac-02993",
      "length": 1138,
      "ok": true,
      "work": 18758
    },
    {
      "certificate_hash": "sha256:4fb7861fe71fdb9a29351bca35b3898e1d5c7fb4ac2c4906120c8b12a041da19",
      "challenge_id": "ac-02028",
      "length": 1142,
      "ok": true,
      "work": 19360
    },
    {
      "certificate_hash": "sha256:352b38d61cec409b14b884c156fb1e3f7c8c1d6847b507bf56b1494499dd1fd3",
      "challenge_id": "ac-08318",
      "length": 1142,
      "ok": true,
      "work": 19314
    },
    {
      "certificate_hash": "sha256:72d7884edcb3ea38f45ec97c35e90c708c66693dd347f63ffe6ce109d0d535a2",
      "challenge_id": "ac-06130",
      "length": 1144,
      "ok": true,
      "work": 25560
    },
    {
      "certificate_hash": "sha256:1ce6b11510e8b62305dfb0d08c75497c0124a0d11ff19de895dfaa419bc9ff8e",
      "challenge_id": "ac-01859",
      "length": 1145,
      "ok": true,
      "work": 20701
    },
    {
      "certificate_hash": "sha256:b502122de6a96e98254b6ee4aa57f815a9d356399a1a55d7dcdfa6e8866110d8",
      "challenge_id": "ac-03688",
      "length": 1146,
      "ok": true,
      "work": 24108
    },
    {
      "certificate_hash": "sha256:42f0b8eca0cbeecd41b0411f56febddbe9efaedb52a960e3b4ccbc0ac358244c",
      "challenge_id": "ac-06755",
      "length": 1146,
      "ok": true,
      "work": 19742
    },
    {
      "certificate_hash": "sha256:e9a366b80a5626eb797320a1d7325bf4abe3fc0a577f71986bc3bbbe8a74b832",
      "challenge_id": "ac-09235",
      "length": 1146,
      "ok": true,
      "work": 18692
    },
    {
      "certificate_hash": "sha256:fa9f6b25afce5f6e93177a36302f9adcff7313449aab549b3d59518ffcb60151",
      "challenge_id": "ac-07385",
      "length": 1147,
      "ok": true,
      "work": 23856
    },
    {
      "certificate_hash": "sha256:84c1cb48d6f01c5943d514b7c0076eb701dd36e99d9cd7a9ae49492dc09f11b1",
      "challenge_id": "ac-04810",
      "length": 1149,
      "ok": true,
      "work": 20359
    },
    {
      "certificate_hash": "sha256:4b99b7fa8b9d2a33686ddfefb088dfcedd48bb049fd13a2b08f802f261825c99",
      "challenge_id": "ac-01968",
      "length": 1155,
      "ok": true,
      "work": 24885
    },
    {
      "certificate_hash": "sha256:4fd9cd51a08d38dd75e6ecb21930ad1cc32dc643471b2d45f6922db18e080522",
      "challenge_id": "ac-05273",
      "length": 1156,
      "ok": true,
      "work": 21179
    },
    {
      "certificate_hash": "sha256:f97b928fd0e7d8f1b485e7537d2fbd4c9625618da6916fe4f501f5da76cb2458",
      "challenge_id": "ac-04086",
      "length": 1157,
      "ok": true,
      "work": 18413
    },
    {
      "certificate_hash": "sha256:cae07a033aec98a285c85abcccf635f27d9f1c9197533f6709bee87a1cf6bb75",
      "challenge_id": "ac-02655",
      "length": 1159,
      "ok": true,
      "work": 19892
    },
    {
      "certificate_hash": "sha256:8f23e6eba0047ede230bf72bc8ff98519713bd739c032b455cab77f4094637b0",
      "challenge_id": "ac-04611",
      "length": 1160,
      "ok": true,
      "work": 19269
    },
    {
      "certificate_hash": "sha256:6660d357659cdca1169154387483aed86b9bc992e8cf319d066b066c678d7f85",
      "challenge_id": "ac-09025",
      "length": 1162,
      "ok": true,
      "work": 19712
    },
    {
      "certificate_hash": "sha256:04f9a46a179265456fb0ed7fdfe7fe3a96fd1bab514d2b05132fb5ec534f9004",
      "challenge_id": "ac-03162",
      "length": 1166,
      "ok": true,
      "work": 19717
    },
    {
      "certificate_hash": "sha256:784a1ea954a25edb96bfe1856bf051a26f448493e42db6b49bdf5ce821c13f1a",
      "challenge_id": "ac-07341",
      "length": 1168,
      "ok": true,
      "work": 21154
    },
    {
      "certificate_hash": "sha256:65ab145d74ba09cf759fee8f86f14e3c604f06a1eb3b80efee69f4f043997cef",
      "challenge_id": "ac-01404",
      "length": 1169,
      "ok": true,
      "work": 20441
    },
    {
      "certificate_hash": "sha256:6c57ead847c374222a678dd9fdbc036a37651bb498eddd9573a2332bcfa6d999",
      "challenge_id": "ac-03221",
      "length": 1175,
      "ok": true,
      "work": 19668
    },
    {
      "certificate_hash": "sha256:97d68f8b43ad0463f507d2811f92b91279cb3a12148b7e880ca8971ad71990fc",
      "challenge_id": "ac-08607",
      "length": 1175,
      "ok": true,
      "work": 19428
    },
    {
      "certificate_hash": "sha256:d3b54313f994253f4783bba978217357d6f42de4b7984da469bc4812111715c2",
      "challenge_id": "ac-07706",
      "length": 1176,
      "ok": true,
      "work": 20308
    },
    {
      "certificate_hash": "sha256:fa119940f71fc4a31d00440deb5f55db37f761387c5ed37e59365a42233bfc2b",
      "challenge_id": "ac-05126",
      "length": 1177,
      "ok": true,
      "work": 19660
    },
    {
      "certificate_hash": "sha256:d69263232986f43418692d2b9b7db5c7cca131b948513e5e0eab0cc838b8e43f",
      "challenge_id": "ac-09936",
      "length": 1178,
      "ok": true,
      "work": 19867
    },
    {
      "certificate_hash": "sha256:930d4a4721ab0272954a77129415f028c8c889f508dd416c4a9d28ad4fe5ccf7",
      "challenge_id": "ac-03834",
      "length": 1181,
      "ok": true,
      "work": 23460
    },
    {
      "certificate_hash": "sha256:0c475bfcf7cc9fdce87827884b05284d4208996a0e72fd1307294c5b8f642e34",
      "challenge_id": "ac-02925",
      "length": 1182,
      "ok": true,
      "work": 25416
    },
    {
      "certificate_hash": "sha256:b1701614cadc0738bca00dfdf71db287c555b925ecef359a68a63bf3f304eabf",
      "challenge_id": "ac-06844",
      "length": 1182,
      "ok": true,
      "work": 20453
    },
    {
      "certificate_hash": "sha256:df571ed6ad4b502552be45614754576e804894c5d1b76d459fb2b401ac75a402",
      "challenge_id": "ac-07509",
      "length": 1183,
      "ok": true,
      "work": 20111
    },
    {
      "certificate_hash": "sha256:665036e4d29c2735c1ab177c2036ba08e7ee94a84fbc1692158f261d71292e14",
      "challenge_id": "ac-01611",
      "length": 1185,
      "ok": true,
      "work": 20017
    },
    {
      "certificate_hash": "sha256:aef6408f57f278782337019ff6108e9fc89e3aa3e017c0ccb20f6a984749e33f",
      "challenge_id": "ac-00364",
      "length": 1188,
      "ok": true,
      "work": 25873
    },
    {
      "certificate_hash": "sha256:4846571cbcc10b58317a6d0bea174605004b9fede75d46a1cec9a79e62c0cdea",
      "challenge_id": "ac-00396",
      "length": 1192,
      "ok": true,
      "work": 20005
    },
    {
      "certificate_hash": "sha256:b64b46ed2eff9d6db3bc3a859fb6201cc8b3d4a5cc2f70eac9456f3d933eac97",
      "challenge_id": "ac-02871",
      "length": 1194,
      "ok": true,
      "work": 20331
    },
    {
      "certificate_hash": "sha256:4544152f4e514e538979dcbc16a10be2d12f70babca5734e5f4aecf1f1594b62",
      "challenge_id": "ac-02660",
      "length": 1195,
      "ok": true,
      "work": 20657
    },
    {
      "certificate_hash": "sha256:99b2bb426a97ef99af3cc4ea331a69788f17a4e20775f5167b702e6e1243eca6",
      "challenge_id": "ac-07596",
      "length": 1196,
      "ok": true,
      "work": 22616
    },
    {
      "certificate_hash": "sha256:8d0a2d0697def6afb5726b6b6cac24797acb742a14b6d18b765bafe77cbd4f3d",
      "challenge_id": "ac-08377",
      "length": 1198,
      "ok": true,
      "work": 19743
    },
    {
      "certificate_hash": "sha256:bcb2bcde376c88c692cf1dc5df89b2fa20d04dc03e9d6eeef9288b1c6db3e472",
      "challenge_id": "ac-00747",
      "length": 1200,
      "ok": true,
      "work": 22464
    },
    {
      "certificate_hash": "sha256:875e4793f8f8f6c20b4492de5a74bba2f81f426a08d0608bcdb60c6cef9c0922",
      "challenge_id": "ac-04782",
      "length": 1200,
      "ok": true,
      "work": 21219
    },
    {
      "certificate_hash": "sha256:db35eaa95b6a5ec30b4447853210f198d5b8f82675bd6acf1d80ecf8ec8ed769",
      "challenge_id": "ac-04910",
      "length": 1201,
      "ok": true,
      "work": 22755
    },
    {
      "certificate_hash": "sha256:d767b768222322f3b710bf827fce87bb5e7ff53263ccd11bcd0ae9647b0006be",
      "challenge_id": "ac-00607",
      "length": 1206,
      "ok": true,
      "work": 21560
    },
    {
      "certificate_hash": "sha256:7fdcac2ec12ddc0fff2f871187450f7aaa89c5be9d07e4dee49fc9c53bab3953",
      "challenge_id": "ac-03463",
      "length": 1209,
      "ok": true,
      "work": 22732
    },
    {
      "certificate_hash": "sha256:10d58e2b73f109548b5363624bd419ee45538c6bc32522fb345635584323152f",
      "challenge_id": "ac-00195",
      "length": 1213,
      "ok": true,
      "work": 20974
    },
    {
      "certificate_hash": "sha256:b601c86f1e2e00dfc64a6fae88d3f7cf3becc5196411d2f2e274c15ea656e1bb",
      "challenge_id": "ac-04505",
      "length": 1217,
      "ok": true,
      "work": 22663
    },
    {
      "certificate_hash": "sha256:77041329256ce9070a9c7d12fdea994e532388ea9bd48a682ab2177cabf56a46",
      "challenge_id": "ac-07343",
      "length": 1220,
      "ok": true,
      "work": 22922
    },
    {
      "certificate_hash": "sha256:5b52f4332c7fe11cd892f9cd3230a4d714f73b66903527876079c6226e2b6b9f",
      "challenge_id": "ac-03912",
      "length": 1222,
      "ok": true,
      "work": 20770
    },
    {
      "certificate_hash": "sha256:84830fe70b55596827ad71f058e99d0a3e7062f7782e12b9f52c6addd591bb2d",
      "challenge_id": "ac-06219",
      "length": 1223,
      "ok": true,
      "work": 22957
    },
    {
      "certificate_hash": "sha256:5dccc4c65ff05136594b5a08a077790381dca9147b758435ee5527b396763b59",
      "challenge_id": "ac-00028",
      "length": 1225,
      "ok": true,
      "work": 20438
    },
    {
      "certificate_hash": "sha256:61ab92a939e2ba2dec6ce850804d3d23fae25e95bf8c21f632c335b659abea9f",
      "challenge_id": "ac-08050",
      "length": 1225,
      "ok": true,
      "work": 20606
    },
    {
      "certificate_hash": "sha256:62a3a95a639ee6bc47bc7ab091e966d8b8ff14ce3c517df6e25ffe94dcaa33fc",
      "challenge_id": "ac-03745",
      "length": 1226,
      "ok": true,
      "work": 22285
    },
    {
      "certificate_hash": "sha256:8adfed676117a1ebba46b7b1d8f8daff27ab6b6dadc690199b36dce30b4b5c44",
      "challenge_id": "ac-04307",
      "length": 1230,
      "ok": true,
      "work": 20616
    },
    {
      "certificate_hash": "sha256:f4b37efa55313cc550b761b2964000e7b08b187f7c9afff461345e97ce74b4c6",
      "challenge_id": "ac-00985",
      "length": 1232,
      "ok": true,
      "work": 21811
    },
    {
      "certificate_hash": "sha256:897e0eb289991098e472aba8f483dcbee3869d1361b237fda7175f3511699476",
      "challenge_id": "ac-04083",
      "length": 1233,
      "ok": true,
      "work": 22814
    },
    {
      "certificate_hash": "sha256:20cf7182d7769e3fbb1d7b54a4e406659caec71022b9df8fca2cabf3a72f08ce",
      "challenge_id": "ac-05708",
      "length": 1236,
      "ok": true,
      "work": 22965
    },
    {
      "certificate_hash": "sha256:6a244cbe58610f6161caa9a3e4c415708814980c4e264f526c3de7f236c7a539",
      "challenge_id": "ac-01324",
      "length": 1237,
      "ok": true,
      "work": 20476
    },
    {
      "certificate_hash": "sha256:bb10571a86d6958c4c5bf6cd9d4919939f428ca48544cd01383d530ff3d1053e",
      "challenge_id": "ac-00647",
      "length": 1239,
      "ok": true,
      "work": 20525
    },
    {
      "certificate_hash": "sha256:7fbb44cc679751b97196feede4df6465092f45913140a32ff5500fd836c9e12e",
      "challenge_id": "ac-00463",
      "length": 1250,
      "ok": true,
      "work": 23383
    },
    {
      "certificate_hash": "sha256:d0b5a2a7285774d9258f69071ccb3d480fb0652205b9e755c2ff0835442366e3",
      "challenge_id": "ac-08148",
      "length": 1259,
      "ok": true,
      "work": 23655
    },
    {
      "certificate_hash": "sha256:b3032bee77a125f7436ab03a4d1c12ff9e79903136ca4110878598ec0fa2c01d",
      "challenge_id": "ac-06988",
      "length": 1263,
      "ok": true,
      "work": 22378
    },
    {
      "certificate_hash": "sha256:c79db0d2f938cc3daaff2cc2a8df6c6d8b4764b7ae725a2265ddf26a27da4981",
      "challenge_id": "ac-02772",
      "length": 1277,
      "ok": true,
      "work": 21687
    },
    {
      "certificate_hash": "sha256:a760fa283cf4f8eac316a6a2704d62b2fc226311d39ce78198f1440f0693f23e",
      "challenge_id": "ac-05564",
      "length": 1277,
      "ok": true,
      "work": 25541
    },
    {
      "certificate_hash": "sha256:0afd6b0431d7e78bec12e2519083da983cca32d09648ed4e82d63417c17c14d1",
      "challenge_id": "ac-03446",
      "length": 1281,
      "ok": true,
      "work": 21499
    },
    {
      "certificate_hash": "sha256:e2c1d62a7c5e0ffe1ccbf05faf3ead6ab5c986b039daa59bcda6eee4021fb587",
      "challenge_id": "ac-00322",
      "length": 1285,
      "ok": true,
      "work": 22316
    },
    {
      "certificate_hash": "sha256:639cf622dd9a8c772eb68e416b384067366f0f46d9743d7f8108d5e12710a8b4",
      "challenge_id": "ac-07908",
      "length": 1288,
      "ok": true,
      "work": 25714
    },
    {
      "certificate_hash": "sha256:a55c353c9034fca0924948ac5eedbcbd94224d5c04d9d95697fd926d53b62398",
      "challenge_id": "ac-01079",
      "length": 1290,
      "ok": true,
      "work": 28776
    },
    {
      "certificate_hash": "sha256:97562c3a58cc6998fae6c1d1e2d1e6ce32295e70d8d43e256af505f5b9c816b8",
      "challenge_id": "ac-03418",
      "length": 1291,
      "ok": true,
      "work": 24440
    },
    {
      "certificate_hash": "sha256:4c441fab1ec988eba81099dd40bb3e45c87b9c2ada4f68e3c235586fc58dd7d2",
      "challenge_id": "ac-09158",
      "length": 1293,
      "ok": true,
      "work": 23500
    },
    {
      "certificate_hash": "sha256:e3e657bd299464ab1271046842f751cb729f0a29005f5f9d7fb183e159b68a3c",
      "challenge_id": "ac-04865",
      "length": 1298,
      "ok": true,
      "work": 22855
    },
    {
      "certificate_hash": "sha256:160130b71beffe7b45e535506155502b66562f21ea995af703830ea7030e363b",
      "challenge_id": "ac-08647",
      "length": 1300,
      "ok": true,
      "work": 22287
    },
    {
      "certificate_hash": "sha256:8dd364cab9fc2fae85fe32cf08d9e2259b60f9701f3feee8fb9e5814b772020f",
      "challenge_id": "ac-03611",
      "length": 1302,
      "ok": true,
      "work": 21308
    },
    {
      "certificate_hash": "sha256:3d197ca18d41ed8b4be3d1cb8bdfd71eb5d799563ac95b3da02a69323278f6fd",
      "challenge_id": "ac-03284",
      "length": 1304,
      "ok": true,
      "work": 25578
    },
    {
      "certificate_hash": "sha256:6a644d8ecee8bde501581d4093ab5ab9e3af3ee944137aa256b6a224b85dc1ff",
      "challenge_id": "ac-03833",
      "length": 1313,
      "ok": true,
      "work": 34667
    },
    {
      "certificate_hash": "sha256:8ceaab864a77a46efd53285d835f95a5470c5fe24a998297a03132cf3faacd6f",
      "challenge_id": "ac-06005",
      "length": 1325,
      "ok": true,
      "work": 22752
    },
    {
      "certificate_hash": "sha256:dde6fa2847ef8236a08b25d6625f4d8c43bd11b0be3220d978c70835288433a9",
      "challenge_id": "ac-06372",
      "length": 1327,
      "ok": true,
      "work": 24295
    },
    {
      "certificate_hash": "sha256:6db9640c188aa7c432ffb4f9d0caa960217b19df687e57ab10ba2cbfd187c80a",
      "challenge_id": "ac-03799",
      "length": 1329,
      "ok": true,
      "work": 24060
    },
    {
      "certificate_hash": "sha256:10fe052613884fea1572b2e54b43d6cc48fdca8928e3187699c0e2218eeb9b64",
      "challenge_id": "ac-05598",
      "length": 1332,
      "ok": true,
      "work": 28883
    },
    {
      "certificate_hash": "sha256:3a7504d920509a7cb13d3e1f7b18bd14b443b39a49ad4d672ee2533ed1f2251b",
      "challenge_id": "ac-00174",
      "length": 1335,
      "ok": true,
      "work": 24509
    },
    {
      "certificate_hash": "sha256:29412f38d6d215b56a3c1d84a58f6dd9d1725de28f24a622acf70113662f47ed",
      "challenge_id": "ac-07302",
      "length": 1336,
      "ok": true,
      "work": 25617
    },
    {
      "certificate_hash": "sha256:4415860adca3ef44d3f56cf7278b30bc40a7734596f8b7434e893ba5e96ddacb",
      "challenge_id": "ac-03273",
      "length": 1338,
      "ok": true,
      "work": 23407
    },
    {
      "certificate_hash": "sha256:8cffacbe0b9fd599c6b9ac49eb985d1e30ce71de045e309806bdc6d87a357e0b",
      "challenge_id": "ac-08652",
      "length": 1356,
      "ok": true,
      "work": 22415
    },
    {
      "certificate_hash": "sha256:81f9cf70987645a3c2c7e5c546e2eb7d66961f362c0c559d997c5d8ed45cca11",
      "challenge_id": "ac-00344",
      "length": 1358,
      "ok": true,
      "work": 23611
    },
    {
      "certificate_hash": "sha256:e33cee49f686ae3a4e0c0e74519592c2a8944cee0adba0a917d5d1048050f3f3",
      "challenge_id": "ac-01224",
      "length": 1361,
      "ok": true,
      "work": 24819
    },
    {
      "certificate_hash": "sha256:773a40954058725ac1e78f27ebeee263f379863af2592d9544c6ee359c49b523",
      "challenge_id": "ac-04860",
      "length": 1366,
      "ok": true,
      "work": 29608
    },
    {
      "certificate_hash": "sha256:3bbf3920733f13f5396893410015321f1ce020d1020b5c724fcc59d1b326e97b",
      "challenge_id": "ac-06653",
      "length": 1366,
      "ok": true,
      "work": 25977
    },
    {
      "certificate_hash": "sha256:164ef5e652977742bbec1189fedb7424849f3ff2e78eafd8548071984ba2dbb0",
      "challenge_id": "ac-07863",
      "length": 1371,
      "ok": true,
      "work": 24127
    },
    {
      "certificate_hash": "sha256:d0bff308de9c75d90ac34aad7519e840ddbef69dc946ee33abe07728d7dab41b",
      "challenge_id": "ac-00836",
      "length": 1373,
      "ok": true,
      "work": 25792
    },
    {
      "certificate_hash": "sha256:ad41325fcf1963931bfa7a872707c8a084df631474ffac4635c4d4a828b463b2",
      "challenge_id": "ac-07164",
      "length": 1374,
      "ok": true,
      "work": 24437
    },
    {
      "certificate_hash": "sha256:2246e0fea92b5d5e8f107ec37081f8f6e3a05d859922401326f71e7d78935dcc",
      "challenge_id": "ac-04817",
      "length": 1394,
      "ok": true,
      "work": 26114
    },
    {
      "certificate_hash": "sha256:74dc85ef3a8ae084eb2787ff743a80019e2eeaf7a55bae9cd8d3409479e698a4",
      "challenge_id": "ac-07189",
      "length": 1395,
      "ok": true,
      "work": 26022
    },
    {
      "certificate_hash": "sha256:463cb1064b59cf8963202952056581e1a40b05194eac89003bd1e1de937d8636",
      "challenge_id": "ac-04053",
      "length": 1399,
      "ok": true,
      "work": 29364
    },
    {
      "certificate_hash": "sha256:9093db7afefa079713ad2ce771503a636322164c3edc26c77b913134d1434511",
      "challenge_id": "ac-04789",
      "length": 1401,
      "ok": true,
      "work": 24979
    },
    {
      "certificate_hash": "sha256:b38bd29bc89ed824c3be5639b37bbb500ebac0c5ab9d1f10d64fd7311c5f56b5",
      "challenge_id": "ac-09112",
      "length": 1402,
      "ok": true,
      "work": 25912
    },
    {
      "certificate_hash": "sha256:db55ea0c973f198332203875470bcea8cf72ca104b7fc3097e743db66e5d3e01",
      "challenge_id": "ac-01260",
      "length": 1410,
      "ok": true,
      "work": 22868
    },
    {
      "certificate_hash": "sha256:3fa1f0e669b6078a3a94c2575919edad7658e97c84c43b877a5b4d232617f003",
      "challenge_id": "ac-08460",
      "length": 1414,
      "ok": true,
      "work": 36090
    },
    {
      "certificate_hash": "sha256:c5694555809b991ace6946acdb00c0c2279e767d54f4fac29e1a5ec7ee43bbdc",
      "challenge_id": "ac-05561",
      "length": 1415,
      "ok": true,
      "work": 26172
    },
    {
      "certificate_hash": "sha256:f03e5fabe409567761233e2154819f7ab18bb0487e4da2a4adc25f483abe9287",
      "challenge_id": "ac-08178",
      "length": 1415,
      "ok": true,
      "work": 24624
    },
    {
      "certificate_hash": "sha256:9704af8094bf5b38b4dc2e53d38a0a34d9c9b42731856ef9a86b2f98790dce43",
      "challenge_id": "ac-00279",
      "length": 1419,
      "ok": true,
      "work": 26601
    },
    {
      "certificate_hash": "sha256:6ab322eb2d48da083e93b1825b15787b91aeb768f3348217f50c4d60f1974574",
      "challenge_id": "ac-00496",
      "length": 1424,
      "ok": true,
      "work": 26561
    },
    {
      "certificate_hash": "sha256:683c240ad88c1e5033020491ade92a47937bea92d208ef146495e25ff8fe0bbc",
      "challenge_id": "ac-08215",
      "length": 1430,
      "ok": true,
      "work": 25576
    },
    {
      "certificate_hash": "sha256:8891f34215083788ca22a3cb2f5afaa0349e09dc6c883a3fee0e4f6b397986d6",
      "challenge_id": "ac-03769",
      "length": 1434,
      "ok": true,
      "work": 24382
    },
    {
      "certificate_hash": "sha256:243c12ad22b7aa82de2c67a7d0d5f3cd573ce87acc826714d834b9816040a3b6",
      "challenge_id": "ac-05958",
      "length": 1448,
      "ok": true,
      "work": 25481
    },
    {
      "certificate_hash": "sha256:be92e173128c79e7655cb994a625a2b575875b65dda2f50ff1dc362989dd081c",
      "challenge_id": "ac-04088",
      "length": 1451,
      "ok": true,
      "work": 27040
    },
    {
      "certificate_hash": "sha256:61e3875c95c0e79f37a476d9eebd8c9664e1819bdb6a85d1ef6a195e273f41b5",
      "challenge_id": "ac-06501",
      "length": 1451,
      "ok": true,
      "work": 27047
    },
    {
      "certificate_hash": "sha256:9cee04bb9da63e4eca6265a47663abbba78785fbea96c7f1a4ab059cade24d95",
      "challenge_id": "ac-06717",
      "length": 1451,
      "ok": true,
      "work": 29344
    },
    {
      "certificate_hash": "sha256:b2541f74c92065b68daf890489e1e6740eb0d3ce03f22f23061da000c2388599",
      "challenge_id": "ac-07790",
      "length": 1456,
      "ok": true,
      "work": 27750
    },
    {
      "certificate_hash": "sha256:b78c270bf5dbc7e05e78108349d4a122ca8877bd283d5ffad0d2ef91c946c33c",
      "challenge_id": "ac-06720",
      "length": 1460,
      "ok": true,
      "work": 26826
    },
    {
      "certificate_hash": "sha256:fd1e9870373ee9103cf4a758122d6cd4f41b07f4a542e90896cee75b602a3384",
      "challenge_id": "ac-06217",
      "length": 1462,
      "ok": true,
      "work": 24516
    },
    {
      "certificate_hash": "sha256:d04f83ec78f604ef7954741dd4d314b66f488c89f7abf99e00368eec6badbde0",
      "challenge_id": "ac-06978",
      "length": 1465,
      "ok": true,
      "work": 26418
    },
    {
      "certificate_hash": "sha256:7ea6093307ca4288cb17c158e960042fc7fdfbe48bff95e06873a6381edd203c",
      "challenge_id": "ac-00204",
      "length": 1468,
      "ok": true,
      "work": 36694
    },
    {
      "certificate_hash": "sha256:898723fb1481891130a21141266350ac87b63fde5f26469ff61cc1c4a791cb74",
      "challenge_id": "ac-09023",
      "length": 1468,
      "ok": true,
      "work": 24038
    },
    {
      "certificate_hash": "sha256:6db0aa5d05bed21bb6cb1f387229f8f9108e7e50a48f87d90213f79cdc65c345",
      "challenge_id": "ac-04965",
      "length": 1480,
      "ok": true,
      "work": 24924
    },
    {
      "certificate_hash": "sha256:363ba171d018bbcee2e083d2b0e28894a26b10c3511ffc268b1176210dfe3d7b",
      "challenge_id": "ac-05465",
      "length": 1480,
      "ok": true,
      "work": 28945
    },
    {
      "certificate_hash": "sha256:d0b14968b08d111c05030c98bd31da6bcfb2fc5766e1554d7be5cd8a76fc6cc9",
      "challenge_id": "ac-00382",
      "length": 1481,
      "ok": true,
      "work": 26748
    },
    {
      "certificate_hash": "sha256:b8574d2d152859a4515d46acadb6b800db2f761a9547cb3700719d07e7a0a55f",
      "challenge_id": "ac-06446",
      "length": 1481,
      "ok": true,
      "work": 25197
    },
    {
      "certificate_hash": "sha256:59c0c6df798f64e7224f2b573ebaf7e799da1d8046c722424f586cdae93cd28c",
      "challenge_id": "ac-03051",
      "length": 1484,
      "ok": true,
      "work": 29026
    },
    {
      "certificate_hash": "sha256:6f198789faa25d45f69f087221a76f6ac1cbb99e5923197340dfecfe20f41791",
      "challenge_id": "ac-04957",
      "length": 1484,
      "ok": true,
      "work": 31291
    },
    {
      "certificate_hash": "sha256:51d12aebc8579114a264736e7f30c72fbf54fda6f0be3e136c77432ffad0d514",
      "challenge_id": "ac-05820",
      "length": 1484,
      "ok": true,
      "work": 30098
    },
    {
      "certificate_hash": "sha256:0c77137dfc610780b7f10b54dc79cf8e3361e9fa16bbff5b3be48f062f92be49",
      "challenge_id": "ac-05380",
      "length": 1491,
      "ok": true,
      "work": 27443
    },
    {
      "certificate_hash": "sha256:fc3168ba8ddcdf82cdb193eef2c87c5277ae315198d567d86474820f7ff80fa5",
      "challenge_id": "ac-05459",
      "length": 1495,
      "ok": true,
      "work": 25612
    },
    {
      "certificate_hash": "sha256:f55664ad25a09fb6ddc0868c1ad416402b5941e71b3c8f881e59e254a59f892e",
      "challenge_id": "ac-06957",
      "length": 1496,
      "ok": true,
      "work": 26282
    },
    {
      "certificate_hash": "sha256:09b0dedd43bb621817b422ca0143064cb4be2a0456a86700fed501e01fd2be2c",
      "challenge_id": "ac-08220",
      "length": 1497,
      "ok": true,
      "work": 27701
    },
    {
      "certificate_hash": "sha256:c98e3858267e8053db8063191082ad6fd0b65ff6556647456d33dc9929ad4158",
      "challenge_id": "ac-01057",
      "length": 1498,
      "ok": true,
      "work": 26677
    }
  ]
}
```

## `submission/stable/part-01.txt`

Solution lines: 500. Bytes: 138221. sha256: `318988ef74966256f495e1132810486947a2578368af954d1cf45c940c256dfb`. Exit code: 0.

```json
{
  "accepted": true,
  "results": [
    {
      "certificate_hash": "sha256:802fcd6722da20fac2dee7879d2bc3c5663f216f44b5f3d0319fa00d7634df39",
      "challenge_id": "sac-01635",
      "length": 10,
      "ok": true,
      "work": 63
    },
    {
      "certificate_hash": "sha256:a4bee59dd25139dcf53c20177ca787a72116d92036125f98870e65d48eb27e53",
      "challenge_id": "sac-08491",
      "length": 10,
      "ok": true,
      "work": 49
    },
    {
      "certificate_hash": "sha256:16dd41134b0363a057939a7b6cb0ee1854f7cf25b09a1102365e7fee769b7a82",
      "challenge_id": "sac-00742",
      "length": 12,
      "ok": true,
      "work": 94
    },
    {
      "certificate_hash": "sha256:d2012e1330584ee7901fb277afe3c0a094dcf9c69e668586c40dfebf0cc99663",
      "challenge_id": "sac-01411",
      "length": 13,
      "ok": true,
      "work": 127
    },
    {
      "certificate_hash": "sha256:71844add73cc3f4cc2e27ce5713d8dbb284a2c7f20470cf8e530549890a91659",
      "challenge_id": "sac-04631",
      "length": 13,
      "ok": true,
      "work": 115
    },
    {
      "certificate_hash": "sha256:a5be57dbb7f5db5c2c95dac4e86a050dda6e650100c15da620a695754da325d8",
      "challenge_id": "sac-01586",
      "length": 15,
      "ok": true,
      "work": 160
    },
    {
      "certificate_hash": "sha256:c892e709aed60acf39f413aafa1b151dfdea03ed3895c629720d35b5620d99e5",
      "challenge_id": "sac-03493",
      "length": 15,
      "ok": true,
      "work": 179
    },
    {
      "certificate_hash": "sha256:3bc20b8c5905861138aa21100f4c42f4b711049d33ed7a2b1e097b836cf4b9a5",
      "challenge_id": "sac-03501",
      "length": 15,
      "ok": true,
      "work": 165
    },
    {
      "certificate_hash": "sha256:2aeb02c11e407e2669cf634f6b86e3abeeb4c51fbeaf1e67936ed500aa5c2a86",
      "challenge_id": "sac-04705",
      "length": 15,
      "ok": true,
      "work": 204
    },
    {
      "certificate_hash": "sha256:12d93e8ced8ceede7c0dabbfcb9ae5eae1940223b58883112dfa233db0a3316b",
      "challenge_id": "sac-07445",
      "length": 15,
      "ok": true,
      "work": 130
    },
    {
      "certificate_hash": "sha256:6fe97a4b347b3878f31768bb5b5d3c171e0ba314e83f213a9cacbe5ce9133ac8",
      "challenge_id": "sac-00488",
      "length": 16,
      "ok": true,
      "work": 153
    },
    {
      "certificate_hash": "sha256:03790f659e0d4079d1c208c8d5f34f0fd0133a7957f488f7ce9c930c82d6ca2e",
      "challenge_id": "sac-00807",
      "length": 16,
      "ok": true,
      "work": 181
    },
    {
      "certificate_hash": "sha256:7e07d0d696c96d75ad40f5bde3a15d66f12d9de82ba774fa4a5deaff1d2caa87",
      "challenge_id": "sac-00894",
      "length": 16,
      "ok": true,
      "work": 197
    },
    {
      "certificate_hash": "sha256:a7c322a2d3fec21cf1c9587bd26b3ab609900771ef44f5497e70281702894b3e",
      "challenge_id": "sac-01751",
      "length": 16,
      "ok": true,
      "work": 169
    },
    {
      "certificate_hash": "sha256:dc676fa8b8ac625f30a84b3c138c3f4396d5d9261ae64c6eba47ba39ffe95155",
      "challenge_id": "sac-01795",
      "length": 16,
      "ok": true,
      "work": 181
    },
    {
      "certificate_hash": "sha256:f6a8ba3cda8a9abea3bdef33a15fb80ca1c69747728031a2074bf4222f278f46",
      "challenge_id": "sac-01808",
      "length": 16,
      "ok": true,
      "work": 174
    },
    {
      "certificate_hash": "sha256:0c58fde68a2314269f9cbccf459e6208648f6a6370451623feae6e709326b24e",
      "challenge_id": "sac-02008",
      "length": 16,
      "ok": true,
      "work": 201
    },
    {
      "certificate_hash": "sha256:df2ab727d2c3375de54945126a291779a25ea6a77ede1d0ef54b7721c1284b7e",
      "challenge_id": "sac-02067",
      "length": 16,
      "ok": true,
      "work": 163
    },
    {
      "certificate_hash": "sha256:e86eb683a45361b1d5477c570a8f47497fbdea71ce32e9751ddfe7359b56c5dd",
      "challenge_id": "sac-02761",
      "length": 16,
      "ok": true,
      "work": 191
    },
    {
      "certificate_hash": "sha256:0821f8b85816dce09a1503c5570a93cee3f65ac306a9380e85976042da0b4738",
      "challenge_id": "sac-03812",
      "length": 16,
      "ok": true,
      "work": 190
    },
    {
      "certificate_hash": "sha256:b428cdaf8b6548d5f084798991717f8025b0264db2919c8f4364d30825d9e351",
      "challenge_id": "sac-04246",
      "length": 16,
      "ok": true,
      "work": 164
    },
    {
      "certificate_hash": "sha256:23ea6b10ce0979838012e4afef34885d565570f14182db3767d466bae44c9789",
      "challenge_id": "sac-05765",
      "length": 16,
      "ok": true,
      "work": 217
    },
    {
      "certificate_hash": "sha256:ff8bf1eb9267a7ad4616fe33e3b728f0a046142b2e26be0171373cc04161dd00",
      "challenge_id": "sac-06467",
      "length": 16,
      "ok": true,
      "work": 170
    },
    {
      "certificate_hash": "sha256:8abd5c6d7c6963ea0ee4be02f7055eb121fefc73d5863c81534f28af041de96b",
      "challenge_id": "sac-06507",
      "length": 16,
      "ok": true,
      "work": 200
    },
    {
      "certificate_hash": "sha256:05cab19ed4eb3a3986517b143063b646234d4e9ca64d2a90e56970fdf1879e94",
      "challenge_id": "sac-06530",
      "length": 16,
      "ok": true,
      "work": 208
    },
    {
      "certificate_hash": "sha256:970b70f2790f71cea334634b5d80c42bc22b2b3f64c0dde3e05d7b8d75e4eedf",
      "challenge_id": "sac-07248",
      "length": 16,
      "ok": true,
      "work": 190
    },
    {
      "certificate_hash": "sha256:ba3a89ead469c5ab9b6ce579a43a7384628308f24a539430845d5857d051aaf4",
      "challenge_id": "sac-07280",
      "length": 16,
      "ok": true,
      "work": 171
    },
    {
      "certificate_hash": "sha256:745e0b311f513ba02603c47dd033799e72b026004892f0dd6889fabd5a10906e",
      "challenge_id": "sac-08374",
      "length": 16,
      "ok": true,
      "work": 180
    },
    {
      "certificate_hash": "sha256:a483c1a31152b5c1cc8a843748ebadab0cd3cdc3dd749b1175ce446fb69dcae0",
      "challenge_id": "sac-08408",
      "length": 16,
      "ok": true,
      "work": 206
    },
    {
      "certificate_hash": "sha256:a10893094d017ba62aea9e44fa3fee115a8b5d2d07837c85c880ec55f121fdd2",
      "challenge_id": "sac-09434",
      "length": 16,
      "ok": true,
      "work": 167
    },
    {
      "certificate_hash": "sha256:f531218f4832013c0e93fe579181e1fc3daad2bf6ef597365b790490b48e2ba1",
      "challenge_id": "sac-09621",
      "length": 16,
      "ok": true,
      "work": 175
    },
    {
      "certificate_hash": "sha256:889b2978663f89779935e7e6a6f40875cac5c699122e222f49f208ee7661e00e",
      "challenge_id": "sac-09846",
      "length": 16,
      "ok": true,
      "work": 189
    },
    {
      "certificate_hash": "sha256:1950dd707548c24bfca129197cb9d00be35bf9a21ad7f98db05e3519b97f64d5",
      "challenge_id": "sac-00236",
      "length": 17,
      "ok": true,
      "work": 194
    },
    {
      "certificate_hash": "sha256:a4cd786a56afc0bccbcf946528a9cab334e7dfc1f6b862b65ff4d95d0ff3bacd",
      "challenge_id": "sac-00343",
      "length": 17,
      "ok": true,
      "work": 213
    },
    {
      "certificate_hash": "sha256:b0c91c7bf7b6f5a14c5ec8969995366f255ea58fd7676e114dde24b4f6db29ac",
      "challenge_id": "sac-02744",
      "length": 17,
      "ok": true,
      "work": 217
    },
    {
      "certificate_hash": "sha256:ca9854fac3cfb61e0cf3adae8713157cea47ad314ea0548f4e37e985868d27fa",
      "challenge_id": "sac-03578",
      "length": 17,
      "ok": true,
      "work": 196
    },
    {
      "certificate_hash": "sha256:cbaad1f56851c26327a9b4c555daf8c626c4fe73054ba4a8915b8e29119fac38",
      "challenge_id": "sac-03953",
      "length": 17,
      "ok": true,
      "work": 235
    },
    {
      "certificate_hash": "sha256:8634b40c5342b7a32fbe574731fc6c4a1bb60c023eb2454a44d02a299378532f",
      "challenge_id": "sac-04136",
      "length": 17,
      "ok": true,
      "work": 215
    },
    {
      "certificate_hash": "sha256:4b47c17cbfc963747b94462f130a016850063e1ff1b897ff1e395e04f86334e2",
      "challenge_id": "sac-04662",
      "length": 17,
      "ok": true,
      "work": 199
    },
    {
      "certificate_hash": "sha256:b6384d65a79cf35b1ce8c82964619de5e2aca95bc3989b1c75db9a5b2e5d1209",
      "challenge_id": "sac-05288",
      "length": 17,
      "ok": true,
      "work": 207
    },
    {
      "certificate_hash": "sha256:bdc4b638a8766c5e7c5ee14e3af939b0d9f9f552ae12bb14536abd44087c3000",
      "challenge_id": "sac-05532",
      "length": 17,
      "ok": true,
      "work": 191
    },
    {
      "certificate_hash": "sha256:ec4b2f9f2a8a6694b61fdfc033f01a262b19b99ab5d80c10fb1aea8803a170db",
      "challenge_id": "sac-06154",
      "length": 17,
      "ok": true,
      "work": 201
    },
    {
      "certificate_hash": "sha256:81ecbb03c8dbb99fb9a68ec4a33826cd6a5abf6be0ca9e2563cfc39d69165eaa",
      "challenge_id": "sac-06232",
      "length": 17,
      "ok": true,
      "work": 217
    },
    {
      "certificate_hash": "sha256:bc78bbf0a04fd9668b106db121763202e767e586e507d065aa437937a7878194",
      "challenge_id": "sac-06305",
      "length": 17,
      "ok": true,
      "work": 202
    },
    {
      "certificate_hash": "sha256:bbd0f49d3dc092a557fddab2e45a5f8473c2f1bd1d91424d7ceb7a92a8096d25",
      "challenge_id": "sac-06318",
      "length": 17,
      "ok": true,
      "work": 175
    },
    {
      "certificate_hash": "sha256:ad1b0fdde15dfa5af0b3d6e566f5aa52dc5a82cef815bf0df051aaa692443b41",
      "challenge_id": "sac-06500",
      "length": 17,
      "ok": true,
      "work": 164
    },
    {
      "certificate_hash": "sha256:45bfa085d6888a658462c71c430baa03a543ec163f2d15c53b3743f8166c08f8",
      "challenge_id": "sac-07565",
      "length": 17,
      "ok": true,
      "work": 208
    },
    {
      "certificate_hash": "sha256:adc1609441f36362b21add1b5a41c29db99209ffe62b13a464ce5979183e9fad",
      "challenge_id": "sac-08495",
      "length": 17,
      "ok": true,
      "work": 189
    },
    {
      "certificate_hash": "sha256:5e7cfd981cdf938c0f77f1d48be5ba977169fedeb79aa2d4894fa18c4f9bcc43",
      "challenge_id": "sac-08671",
      "length": 17,
      "ok": true,
      "work": 188
    },
    {
      "certificate_hash": "sha256:c5e5a86de6b6a6cce1dbceaf49f8c3ae95ea44818727ed380e4e69f924d579c7",
      "challenge_id": "sac-09951",
      "length": 17,
      "ok": true,
      "work": 192
    },
    {
      "certificate_hash": "sha256:2fe4034cf60712e45df0b4be4f000e5613262190c1927bca8c3e4b842253096a",
      "challenge_id": "sac-01143",
      "length": 18,
      "ok": true,
      "work": 231
    },
    {
      "certificate_hash": "sha256:f2bcce062259cf29cf7c53276c45d3268b1e2f958ca96210131732fac95b88a9",
      "challenge_id": "sac-02634",
      "length": 18,
      "ok": true,
      "work": 221
    },
    {
      "certificate_hash": "sha256:332ee368c2b474ffa3b4d344a988f1a66a3a7731cbd991ef9a0656a9f0f34f8a",
      "challenge_id": "sac-03108",
      "length": 18,
      "ok": true,
      "work": 216
    },
    {
      "certificate_hash": "sha256:e60d3e54a7851ccbb325dd76b950506cc3895ff677b702854588cb010c47c48f",
      "challenge_id": "sac-03448",
      "length": 18,
      "ok": true,
      "work": 230
    },
    {
      "certificate_hash": "sha256:ae930a5dd9d94fe74305b783a0fe560e9ac75424e092412c3a452d8c456ac990",
      "challenge_id": "sac-03756",
      "length": 18,
      "ok": true,
      "work": 215
    },
    {
      "certificate_hash": "sha256:ecd4e3a83e38ef529da016f48ef46085356973208f81d52af0400c49dd51d738",
      "challenge_id": "sac-03928",
      "length": 18,
      "ok": true,
      "work": 219
    },
    {
      "certificate_hash": "sha256:6dd7f64100e848dc7e83ff718ffecc171b0e72f060e9a2dc9af8e681fc91597e",
      "challenge_id": "sac-03932",
      "length": 18,
      "ok": true,
      "work": 231
    },
    {
      "certificate_hash": "sha256:ff4c37c341598e91b2f50712552d87a62fe65cfa85a893c316c1644e8c5d6aeb",
      "challenge_id": "sac-04272",
      "length": 18,
      "ok": true,
      "work": 246
    },
    {
      "certificate_hash": "sha256:e8d0df72e4d5619d8ccc5ae19ab8c1b305beb76665319b5a7ccb7b2f3ab1dbcc",
      "challenge_id": "sac-04337",
      "length": 18,
      "ok": true,
      "work": 219
    },
    {
      "certificate_hash": "sha256:d55efb333aa27ec3e847d855cf2940cc9a8e107d6357af33d4949883b2c9f784",
      "challenge_id": "sac-05258",
      "length": 18,
      "ok": true,
      "work": 253
    },
    {
      "certificate_hash": "sha256:ffe44353707894eef320953bee919df257831ace35013365a3e22f8e815134c8",
      "challenge_id": "sac-05305",
      "length": 18,
      "ok": true,
      "work": 214
    },
    {
      "certificate_hash": "sha256:980e7c94f5b855aaf36e93ec7db9bf0d71de8f053bb982c6f9aba66877202b6a",
      "challenge_id": "sac-05320",
      "length": 18,
      "ok": true,
      "work": 221
    },
    {
      "certificate_hash": "sha256:36e66ebcfa9070b54523f0c6fd3b1b2ee619d5da5b58bfd37b787d7a9b3ffefd",
      "challenge_id": "sac-05625",
      "length": 18,
      "ok": true,
      "work": 218
    },
    {
      "certificate_hash": "sha256:749e84edffd1747395dd3bd4a7b12a53b614e7ef946e12a7b2bd2c0dc25a3261",
      "challenge_id": "sac-06244",
      "length": 18,
      "ok": true,
      "work": 230
    },
    {
      "certificate_hash": "sha256:ecf091045c7eb56e93a9e6b8f8cd5c89e3ec7f00086b29d574bdaf984b2cae51",
      "challenge_id": "sac-06821",
      "length": 18,
      "ok": true,
      "work": 223
    },
    {
      "certificate_hash": "sha256:f4857e7c66e82fc65be1d730738f9c6e2deac5ba53a492a67ec044377d40f5c8",
      "challenge_id": "sac-07106",
      "length": 18,
      "ok": true,
      "work": 234
    },
    {
      "certificate_hash": "sha256:cdb38606bd2a4b900e9a1ce2e000a88241f15cc3b2b5466d7905c44094a19435",
      "challenge_id": "sac-09292",
      "length": 18,
      "ok": true,
      "work": 236
    },
    {
      "certificate_hash": "sha256:f7bf22503f39ea13e4a3d33f568febc13516cb8b7990d3bb1d79af78d4ce0b2b",
      "challenge_id": "sac-00977",
      "length": 19,
      "ok": true,
      "work": 225
    },
    {
      "certificate_hash": "sha256:e7550a7484960ac49a64e2a4d39a484e8f1e920e454557380647ea5739c75ece",
      "challenge_id": "sac-08580",
      "length": 19,
      "ok": true,
      "work": 253
    },
    {
      "certificate_hash": "sha256:0b52d4f222b88a1797460797af81b6a0ce6a8c17cd3ab4073bc27eb2063b7d50",
      "challenge_id": "sac-09594",
      "length": 19,
      "ok": true,
      "work": 188
    },
    {
      "certificate_hash": "sha256:f5139217de6d878cb25850069abba8611c9a116ad1a71dcbbaf656d2d70f7381",
      "challenge_id": "sac-00705",
      "length": 20,
      "ok": true,
      "work": 290
    },
    {
      "certificate_hash": "sha256:fda2fc3287969984827989213d8b98142794c41a797a06e294f881e9a7cab6f9",
      "challenge_id": "sac-03855",
      "length": 20,
      "ok": true,
      "work": 257
    },
    {
      "certificate_hash": "sha256:0c5fb32bdbc157647f87aec0d91678fb01a3564e6e8ad22244e6b19da1444689",
      "challenge_id": "sac-04359",
      "length": 20,
      "ok": true,
      "work": 176
    },
    {
      "certificate_hash": "sha256:811f8285dd3691f481324d8de7a3319aad97f2282662047ca8fc192fa6da6f37",
      "challenge_id": "sac-05896",
      "length": 20,
      "ok": true,
      "work": 267
    },
    {
      "certificate_hash": "sha256:ded5c216c75717dda672adcadd7a00d90e4c4ce6e3fceb97ad62b585f966df3f",
      "challenge_id": "sac-06645",
      "length": 20,
      "ok": true,
      "work": 311
    },
    {
      "certificate_hash": "sha256:622b7e771d271757bb31a36126456ad907cd73725f15bac0c31dba70ca807f77",
      "challenge_id": "sac-10029",
      "length": 20,
      "ok": true,
      "work": 252
    },
    {
      "certificate_hash": "sha256:b8815b833fe38835605156294cdba35d843dad69d13281d667a15a265582007d",
      "challenge_id": "sac-06225",
      "length": 21,
      "ok": true,
      "work": 222
    },
    {
      "certificate_hash": "sha256:077aae67d24bc39cf9e103bdb0426df836b88e7e641bdc6520ed54a52cd28023",
      "challenge_id": "sac-03576",
      "length": 22,
      "ok": true,
      "work": 288
    },
    {
      "certificate_hash": "sha256:ba08219be5e5b37c2dc0fe9b2a9e4a0e4524a34cefcd1639c416c3839843a2c0",
      "challenge_id": "sac-08327",
      "length": 22,
      "ok": true,
      "work": 224
    },
    {
      "certificate_hash": "sha256:de81f54bac7cb6bfeff9d1a03dbca8e7101327195b9fc8f72f7a278370f72f30",
      "challenge_id": "sac-09058",
      "length": 22,
      "ok": true,
      "work": 306
    },
    {
      "certificate_hash": "sha256:ae4a75cb5d10539edec4b273981f3258c344d5bff16dbcaae44bc3ae476fd5c2",
      "challenge_id": "sac-07723",
      "length": 23,
      "ok": true,
      "work": 319
    },
    {
      "certificate_hash": "sha256:8db79be5af31673075f59fea84de958e36e40b8f51bd7f8722081b03d315c1d7",
      "challenge_id": "sac-00337",
      "length": 24,
      "ok": true,
      "work": 354
    },
    {
      "certificate_hash": "sha256:c579ee41f11ee8c60c8e9a8e3fffb586c8c7e65f2a7f8ebaef47290c89fa26a2",
      "challenge_id": "sac-07852",
      "length": 25,
      "ok": true,
      "work": 312
    },
    {
      "certificate_hash": "sha256:0b94d0761aa39cf6d19a0f6a6b1cb12851fa26c74593621bc755ae5b49eeedf3",
      "challenge_id": "sac-10115",
      "length": 25,
      "ok": true,
      "work": 288
    },
    {
      "certificate_hash": "sha256:7f183b4aec3440a2dda793bb78a3951b4080365fc2e6dbb8fd90e0b8789893a6",
      "challenge_id": "sac-02989",
      "length": 26,
      "ok": true,
      "work": 371
    },
    {
      "certificate_hash": "sha256:fc9d174c85858f18d6af7f9417371c0ac67e4116db2f1f949d883b6898c38270",
      "challenge_id": "sac-05668",
      "length": 26,
      "ok": true,
      "work": 376
    },
    {
      "certificate_hash": "sha256:11b432237a6650de38c714f97bda220f2ad625996a62299e4aba8a85ec658873",
      "challenge_id": "sac-05091",
      "length": 27,
      "ok": true,
      "work": 482
    },
    {
      "certificate_hash": "sha256:5207c9808c1482448a93e926b32302f07f3fff9451c89ccc4ca269bd0be692ab",
      "challenge_id": "sac-02661",
      "length": 29,
      "ok": true,
      "work": 408
    },
    {
      "certificate_hash": "sha256:b62dd87b0a9e2f9ddbc8dad3a2f816ec117eb002b9f03965c00e7f35a31fabbe",
      "challenge_id": "sac-08587",
      "length": 29,
      "ok": true,
      "work": 376
    },
    {
      "certificate_hash": "sha256:ab810cc15551894104e893ed07c079a9df8255b3e348cc227cf1cff72108d6a8",
      "challenge_id": "sac-08702",
      "length": 29,
      "ok": true,
      "work": 384
    },
    {
      "certificate_hash": "sha256:d2e672721ecce00ebcc9a37018e544e1a184fd5e2f0d9504fda2fa3d7aeb7bb8",
      "challenge_id": "sac-08449",
      "length": 31,
      "ok": true,
      "work": 426
    },
    {
      "certificate_hash": "sha256:130a3c2bf99cdda48d2734482cfce086c7577746ad243e398d0c85e7b4868480",
      "challenge_id": "sac-03945",
      "length": 32,
      "ok": true,
      "work": 448
    },
    {
      "certificate_hash": "sha256:06e09060dd70228233389a7319a46b70cf010aeea78781b168cec31d2171ccaa",
      "challenge_id": "sac-00484",
      "length": 34,
      "ok": true,
      "work": 452
    },
    {
      "certificate_hash": "sha256:140819cb2aa11260346e12e67ac61fe7c9fa8712086bcd04f3f227515da5513c",
      "challenge_id": "sac-03644",
      "length": 35,
      "ok": true,
      "work": 544
    },
    {
      "certificate_hash": "sha256:20e966520825c0e99fae6bba6f9f3812c739fa357512079b75a54f2ef007f617",
      "challenge_id": "sac-07673",
      "length": 35,
      "ok": true,
      "work": 555
    },
    {
      "certificate_hash": "sha256:d94856eb9679f20ba48c9427bf67abbf8ed0a539524aa21e8125ebf96a61ae2f",
      "challenge_id": "sac-07084",
      "length": 36,
      "ok": true,
      "work": 541
    },
    {
      "certificate_hash": "sha256:3e1b59be277ed143e72ed06ef55213bfe3cfc47a3e84f796392de2909ec115fb",
      "challenge_id": "sac-01561",
      "length": 38,
      "ok": true,
      "work": 645
    },
    {
      "certificate_hash": "sha256:fd622ebf46859a0a04e0413dc988953637181d46b0cc12751bfbc198131a9e23",
      "challenge_id": "sac-05558",
      "length": 39,
      "ok": true,
      "work": 546
    },
    {
      "certificate_hash": "sha256:47e2704c84d96ab9c0159e589f8773ec979431a8485e377d8846663e2743e819",
      "challenge_id": "sac-04278",
      "length": 40,
      "ok": true,
      "work": 491
    },
    {
      "certificate_hash": "sha256:1dcd8db8f8db22ba907cdf2888fe3ec390bd101656b0a3a3c0bf93f02e21cabf",
      "challenge_id": "sac-08263",
      "length": 41,
      "ok": true,
      "work": 501
    },
    {
      "certificate_hash": "sha256:ac2b541d2e79a69c408dcafc4f513ceed82bfaf8a0d38bedbf64a996bf9d795d",
      "challenge_id": "sac-07163",
      "length": 42,
      "ok": true,
      "work": 610
    },
    {
      "certificate_hash": "sha256:6065e88c981a8c03d945f03bab458f8fe3ad227c43d263e47c8b8fa769c13639",
      "challenge_id": "sac-05703",
      "length": 43,
      "ok": true,
      "work": 531
    },
    {
      "certificate_hash": "sha256:4cccbe1174f2cfdeb523d09a24fbfd19f20daba4df2f0ed84524d0048d16294a",
      "challenge_id": "sac-01217",
      "length": 44,
      "ok": true,
      "work": 508
    },
    {
      "certificate_hash": "sha256:0a859000fece75d7a7819b90efb8cf64887973561feec44de32c0c208be7984d",
      "challenge_id": "sac-01685",
      "length": 44,
      "ok": true,
      "work": 652
    },
    {
      "certificate_hash": "sha256:fa8c206e0180bd531cc4d635e65a5081bcd3569ec20bac2920c55a2db3d4f26e",
      "challenge_id": "sac-00104",
      "length": 45,
      "ok": true,
      "work": 517
    },
    {
      "certificate_hash": "sha256:940bb2051c4196f526546ea4f2083d788a325e9068b4a833c8c31070c5f0ff68",
      "challenge_id": "sac-08920",
      "length": 45,
      "ok": true,
      "work": 772
    },
    {
      "certificate_hash": "sha256:3eec0ecdc6b3524b9ad42a4e178ebf3182499356a0ea9234b0990c3500577e0a",
      "challenge_id": "sac-06960",
      "length": 47,
      "ok": true,
      "work": 556
    },
    {
      "certificate_hash": "sha256:b2dca05dd793d66a0891626e336be7a920f6aef981ef7f514ce74d352d57a549",
      "challenge_id": "sac-04999",
      "length": 49,
      "ok": true,
      "work": 620
    },
    {
      "certificate_hash": "sha256:02b4b5871cb50c03e78173b93eda3c64a0c91ad6ce84ec54d37445efa3d8812c",
      "challenge_id": "sac-06639",
      "length": 49,
      "ok": true,
      "work": 711
    },
    {
      "certificate_hash": "sha256:597adf71f86e46a34788e9b859bf017645f6a90fa0290a7e15add33ca173b421",
      "challenge_id": "sac-00201",
      "length": 50,
      "ok": true,
      "work": 705
    },
    {
      "certificate_hash": "sha256:b0a44a879e35c2c41dd93f3abc5396f465f73a3fe41f0190bafb3b32e0e7d425",
      "challenge_id": "sac-05262",
      "length": 50,
      "ok": true,
      "work": 732
    },
    {
      "certificate_hash": "sha256:f6b8baefa0479ed612f5496ff55a68d1811a59087dc643251f400409774ac980",
      "challenge_id": "sac-05578",
      "length": 51,
      "ok": true,
      "work": 705
    },
    {
      "certificate_hash": "sha256:19d0002738889e4cb7b58cd60a544342ab6011651df49046b30f7c69b21f35d4",
      "challenge_id": "sac-05393",
      "length": 52,
      "ok": true,
      "work": 716
    },
    {
      "certificate_hash": "sha256:97886c72d58b3ce25df93cbecd59dceda821713824859a500855a323716b3a6b",
      "challenge_id": "sac-05653",
      "length": 52,
      "ok": true,
      "work": 671
    },
    {
      "certificate_hash": "sha256:19ea973a371ecf2de64777d949b8a204887331a7ddd6f0adabc14bf06d6f55e4",
      "challenge_id": "sac-00150",
      "length": 56,
      "ok": true,
      "work": 870
    },
    {
      "certificate_hash": "sha256:a36e7320d08c9c2f47bd721a14a46a42a422b344e642b5975c0ab0ee7b22b33a",
      "challenge_id": "sac-04316",
      "length": 56,
      "ok": true,
      "work": 841
    },
    {
      "certificate_hash": "sha256:fa8aaeb1a39d254d644d57eb446ff86f7312d2f15d2e05f704ca1a0b0b5b98f3",
      "challenge_id": "sac-08646",
      "length": 57,
      "ok": true,
      "work": 764
    },
    {
      "certificate_hash": "sha256:8b56cd5dc4c690d5eaa7cb9de3aeb576c407b655d19bc53f402aa2e05e232e91",
      "challenge_id": "sac-09230",
      "length": 58,
      "ok": true,
      "work": 1048
    },
    {
      "certificate_hash": "sha256:6afc122fc27940405811a10dff0a69763a20bec5eb08ccb0c34f8eb146c666ac",
      "challenge_id": "sac-09839",
      "length": 59,
      "ok": true,
      "work": 870
    },
    {
      "certificate_hash": "sha256:9ee45598a4eb40193c3d4756dafe4959e45628ba93b3e9c7d6dcc91f95c0cb8e",
      "challenge_id": "sac-09868",
      "length": 59,
      "ok": true,
      "work": 756
    },
    {
      "certificate_hash": "sha256:dd39af47e4692744a5397fab69010a27362c8819638fd364c72035d44104c86a",
      "challenge_id": "sac-06124",
      "length": 61,
      "ok": true,
      "work": 1097
    },
    {
      "certificate_hash": "sha256:7f49b799c22420de64c5334167707df455c4e2e89b5c779e0b20bbf76eb707af",
      "challenge_id": "sac-06898",
      "length": 61,
      "ok": true,
      "work": 892
    },
    {
      "certificate_hash": "sha256:7aed9ae2f6a43ce6af591d76e10541ad7965d60af983cf403fcba8de3b6fc96e",
      "challenge_id": "sac-04739",
      "length": 62,
      "ok": true,
      "work": 1066
    },
    {
      "certificate_hash": "sha256:b8ba73c8a2981765618ba99ac7471add752edf0f6ad0d29e83e96c71d2f001f5",
      "challenge_id": "sac-09870",
      "length": 62,
      "ok": true,
      "work": 1106
    },
    {
      "certificate_hash": "sha256:7110511229173dc1703ca147527970155fab769124ebd7b7db5f290dc5aaff1e",
      "challenge_id": "sac-07004",
      "length": 64,
      "ok": true,
      "work": 880
    },
    {
      "certificate_hash": "sha256:8ca8f3a6a7f3f5e72770325407281245ffc5fdecf2ab4a86bdf729797ae89b86",
      "challenge_id": "sac-04157",
      "length": 65,
      "ok": true,
      "work": 1026
    },
    {
      "certificate_hash": "sha256:aa39a36221094e2ea2286ddcc1c0110c8a1e86841b5a093d428d5d372936fa99",
      "challenge_id": "sac-02061",
      "length": 67,
      "ok": true,
      "work": 1240
    },
    {
      "certificate_hash": "sha256:5016a2b91958a845ddc5826415d4c5928d5dd4b25cbe21aad2f0bb664cc2bfec",
      "challenge_id": "sac-05418",
      "length": 67,
      "ok": true,
      "work": 1017
    },
    {
      "certificate_hash": "sha256:6f34fa43bfedc3c02fc7d60c0e26f36003a5770b6825e9eb62779f633bda4599",
      "challenge_id": "sac-00541",
      "length": 68,
      "ok": true,
      "work": 1349
    },
    {
      "certificate_hash": "sha256:a9751fc13ca7ef525656bb091bc0eb81d201d9584e60a7add1d0e2e580182bf6",
      "challenge_id": "sac-01759",
      "length": 68,
      "ok": true,
      "work": 990
    },
    {
      "certificate_hash": "sha256:c4ab5522a32390602305e0b5fbcd44925fc476573f7bffb63c5ec864505d4fe2",
      "challenge_id": "sac-03679",
      "length": 69,
      "ok": true,
      "work": 1003
    },
    {
      "certificate_hash": "sha256:559e980c927d3fc4766de7c242f259f12412ad4b31f8fa143c3736ce36e80801",
      "challenge_id": "sac-00678",
      "length": 70,
      "ok": true,
      "work": 1080
    },
    {
      "certificate_hash": "sha256:f7078ae3b61744dd4bd1ffed0484d25364c81b44f06ddfaf2a6e6d046d0c18f4",
      "challenge_id": "sac-01708",
      "length": 70,
      "ok": true,
      "work": 1156
    },
    {
      "certificate_hash": "sha256:b9fac2dd1140dc679625cdc3b52a4bc9910319327549b6034f2a21231b32e623",
      "challenge_id": "sac-07434",
      "length": 72,
      "ok": true,
      "work": 1330
    },
    {
      "certificate_hash": "sha256:18a1f40c909c284355b81fba67a02c5741f95e03052892a26af927fccc169c91",
      "challenge_id": "sac-01198",
      "length": 73,
      "ok": true,
      "work": 978
    },
    {
      "certificate_hash": "sha256:7c8add158503db8d3bfaf90e819d06a318a6fb1f9062cb201a7d3711346c77ca",
      "challenge_id": "sac-09267",
      "length": 73,
      "ok": true,
      "work": 1229
    },
    {
      "certificate_hash": "sha256:9d974277081cab98a95228780dddf4e661c1c0bdc691c9ddc15b04f01285bb41",
      "challenge_id": "sac-08252",
      "length": 74,
      "ok": true,
      "work": 1030
    },
    {
      "certificate_hash": "sha256:93f2ae2c9dc14ed1f1a0a552469162a8a31fe10fbdc07633c097701bdc46d5ae",
      "challenge_id": "sac-09776",
      "length": 74,
      "ok": true,
      "work": 984
    },
    {
      "certificate_hash": "sha256:81a413261fc995bccec0254167553ec6dd9447670f0281805f6003568307fe6e",
      "challenge_id": "sac-04211",
      "length": 75,
      "ok": true,
      "work": 1063
    },
    {
      "certificate_hash": "sha256:ccd3584bd504b768106c4955bca55017af10736832f4c1462fc32f00df584787",
      "challenge_id": "sac-09964",
      "length": 78,
      "ok": true,
      "work": 1193
    },
    {
      "certificate_hash": "sha256:4097a86f3434247b50bc3e66fd7af6c0fb63d35f154531fcde58c06a76d650a1",
      "challenge_id": "sac-08469",
      "length": 79,
      "ok": true,
      "work": 1188
    },
    {
      "certificate_hash": "sha256:caa50ddaf1b5996bb5d6b718c6b6124d84c209f1f8056a9d4fca1d5b8f3f13f0",
      "challenge_id": "sac-05702",
      "length": 81,
      "ok": true,
      "work": 1295
    },
    {
      "certificate_hash": "sha256:8c6b7885316ce350baf0d4915972dd255e495fe3a3331239d59b4cf1980c7d8d",
      "challenge_id": "sac-08394",
      "length": 81,
      "ok": true,
      "work": 1152
    },
    {
      "certificate_hash": "sha256:9272d86b98e2bb13994868922205cc7badbfdf339eb7a71d876daf1e273ac9bf",
      "challenge_id": "sac-08649",
      "length": 82,
      "ok": true,
      "work": 1090
    },
    {
      "certificate_hash": "sha256:590fa7274cf860ba3fbc39420238263cdb119fe54085c7348a1319cd001e043b",
      "challenge_id": "sac-01089",
      "length": 83,
      "ok": true,
      "work": 1519
    },
    {
      "certificate_hash": "sha256:e2296786088620d42b82d1f170789c96801680fa93884160920828f806f8625d",
      "challenge_id": "sac-07492",
      "length": 83,
      "ok": true,
      "work": 1683
    },
    {
      "certificate_hash": "sha256:4448dae44553de4d95f3572959ce7fd782a494c27bd8e465bbc4e6198a879d40",
      "challenge_id": "sac-07542",
      "length": 83,
      "ok": true,
      "work": 1146
    },
    {
      "certificate_hash": "sha256:c3d608f1b679cb69b5f75f302b403ff17522cfebc4c2cd43874f4b753a634c67",
      "challenge_id": "sac-09825",
      "length": 83,
      "ok": true,
      "work": 1085
    },
    {
      "certificate_hash": "sha256:ad7ac42a9803db18fed86a961317b7a3d78a1708b214423206493edfee036ac4",
      "challenge_id": "sac-05343",
      "length": 84,
      "ok": true,
      "work": 1231
    },
    {
      "certificate_hash": "sha256:a6dc3e4b178454a7437ef43314482d0a077989e37d6d55edacdd14abe00f74cc",
      "challenge_id": "sac-05064",
      "length": 86,
      "ok": true,
      "work": 1180
    },
    {
      "certificate_hash": "sha256:b3b8391d8cb8eb13ae5ab691710b9fb567768d22c1212e6033bc5ddecadf773a",
      "challenge_id": "sac-05659",
      "length": 87,
      "ok": true,
      "work": 1341
    },
    {
      "certificate_hash": "sha256:3e383a20a1aae4f35d159708ac07ce14819ec487d28ca1f0bde8fae977d0e989",
      "challenge_id": "sac-00145",
      "length": 89,
      "ok": true,
      "work": 1226
    },
    {
      "certificate_hash": "sha256:9ec4ab24aa1b69f84af9e7c17f9a26e0e64ebf43d5511ff020616c9f92dd1986",
      "challenge_id": "sac-00171",
      "length": 90,
      "ok": true,
      "work": 1280
    },
    {
      "certificate_hash": "sha256:2cd2705b3ab7a13f9a6200284130f7d31b686dfb6bad8b3e93e8423e0ba197f1",
      "challenge_id": "sac-00845",
      "length": 90,
      "ok": true,
      "work": 1283
    },
    {
      "certificate_hash": "sha256:f763a783018bf71d0e2062b96c5a16fc34ff1601b705d92a798d4f84c9674d6b",
      "challenge_id": "sac-05911",
      "length": 90,
      "ok": true,
      "work": 1375
    },
    {
      "certificate_hash": "sha256:26e3a57e654586b395a652ac988fccb70ffb493e95e326a3a6e3ede3a4d5690d",
      "challenge_id": "sac-00576",
      "length": 91,
      "ok": true,
      "work": 1266
    },
    {
      "certificate_hash": "sha256:18cd48ed28b7288a893ac8266aaa9671198323ac94cc3baf6a221100c9285a15",
      "challenge_id": "sac-05410",
      "length": 91,
      "ok": true,
      "work": 1438
    },
    {
      "certificate_hash": "sha256:c8f6733739053cf7ba47342aa160fdf9ea3e16a2716c1247046053759aa6ce13",
      "challenge_id": "sac-06582",
      "length": 91,
      "ok": true,
      "work": 1316
    },
    {
      "certificate_hash": "sha256:26ce919a59721b980256fbd6909ca68e9698085c76253a250fae2fb649d694e1",
      "challenge_id": "sac-09243",
      "length": 91,
      "ok": true,
      "work": 1129
    },
    {
      "certificate_hash": "sha256:b329856a5696de024d1ec67739861adec49ce29404025fcb7e280dde7a8f2d5a",
      "challenge_id": "sac-06299",
      "length": 92,
      "ok": true,
      "work": 1383
    },
    {
      "certificate_hash": "sha256:c0faf421240cba561bf89712fd91112912de694b07f1dc7f3825d697a27ff054",
      "challenge_id": "sac-05137",
      "length": 93,
      "ok": true,
      "work": 1290
    },
    {
      "certificate_hash": "sha256:b25fb5a7fb4091ab3b4af5e3f7fc81965de23b92d164c568991bdf34c16c8c8d",
      "challenge_id": "sac-01734",
      "length": 94,
      "ok": true,
      "work": 1302
    },
    {
      "certificate_hash": "sha256:3b1a9ccd88e5ab263e711b40955821a1bf5ead2952e9581e3abe10a610f4a631",
      "challenge_id": "sac-04308",
      "length": 94,
      "ok": true,
      "work": 1189
    },
    {
      "certificate_hash": "sha256:2507fa3dbe5b9c1e14803c2cad72338665dd161e877ee2caf28a386718870282",
      "challenge_id": "sac-07910",
      "length": 94,
      "ok": true,
      "work": 1475
    },
    {
      "certificate_hash": "sha256:fed190121706fec02a834a7eb7491a2c8128f29f2d1a59987367988f194f69d3",
      "challenge_id": "sac-09259",
      "length": 94,
      "ok": true,
      "work": 1393
    },
    {
      "certificate_hash": "sha256:d3414be4e66c26f851c626603440bdc6fa76e0c1b438d115fcc24af8a1c60a55",
      "challenge_id": "sac-01113",
      "length": 95,
      "ok": true,
      "work": 1417
    },
    {
      "certificate_hash": "sha256:8c31caf7692454c8a7854fb253d62593e04c952c367db7e6c42274c44dbf86f3",
      "challenge_id": "sac-01885",
      "length": 96,
      "ok": true,
      "work": 1494
    },
    {
      "certificate_hash": "sha256:f143e8c38fd32ecafd5ea2aa8743e3d3684216a6a980d2ef33adc5c6de6350df",
      "challenge_id": "sac-08411",
      "length": 96,
      "ok": true,
      "work": 1366
    },
    {
      "certificate_hash": "sha256:6c6dd63cc24260cb8fbfdab2dd2c89289e3bf7dfa395538d42389b43f4e3baba",
      "challenge_id": "sac-02315",
      "length": 97,
      "ok": true,
      "work": 1342
    },
    {
      "certificate_hash": "sha256:28ee7b19c3c3472edf1cf84fbb0f04fc969d0024696f65f3119640c07f358f73",
      "challenge_id": "sac-05452",
      "length": 97,
      "ok": true,
      "work": 1361
    },
    {
      "certificate_hash": "sha256:f1bb65b4dbf4f7b111aa82e25df38bcf04cef96bee44b79dac5dc6917586c09e",
      "challenge_id": "sac-08101",
      "length": 97,
      "ok": true,
      "work": 1555
    },
    {
      "certificate_hash": "sha256:cb2328130760dea91690576e9f84b015c0af813e8945581ae7ebc4daa9cba3ac",
      "challenge_id": "sac-03084",
      "length": 98,
      "ok": true,
      "work": 1370
    },
    {
      "certificate_hash": "sha256:3a1882367ec2e5978e48c7a41540a09a9e021fbd75c5221ccf31d9ad7605365f",
      "challenge_id": "sac-05407",
      "length": 98,
      "ok": true,
      "work": 1438
    },
    {
      "certificate_hash": "sha256:8ba1542daf6c27cefa704e8363fc231ce99662871e9a54aef392f2b72400b50b",
      "challenge_id": "sac-05731",
      "length": 98,
      "ok": true,
      "work": 1491
    },
    {
      "certificate_hash": "sha256:fd6e66c77ef1a5c2b3868a7eb1b67ddb70d6e2d87b01b025fdd53d428a795966",
      "challenge_id": "sac-00428",
      "length": 99,
      "ok": true,
      "work": 1473
    },
    {
      "certificate_hash": "sha256:d0fd1151462f5a745251b0ea248e80ae417cc89c3d1ea3887e4d8006349835a3",
      "challenge_id": "sac-01359",
      "length": 99,
      "ok": true,
      "work": 1623
    },
    {
      "certificate_hash": "sha256:774f2235c87b31c8133af4263482afa6b071ee5bc5fba2c8d6757ad1b7eb1a34",
      "challenge_id": "sac-01350",
      "length": 100,
      "ok": true,
      "work": 1470
    },
    {
      "certificate_hash": "sha256:40de80f00d49e740308cbf0a4c9bfeaa75e71e332e646be5f74bc882f73b2289",
      "challenge_id": "sac-01925",
      "length": 100,
      "ok": true,
      "work": 1408
    },
    {
      "certificate_hash": "sha256:d3236e7787f2f1d4c10699f572c3f05267df8b0ea83539d5a2b3ac5f146450b8",
      "challenge_id": "sac-08806",
      "length": 100,
      "ok": true,
      "work": 1503
    },
    {
      "certificate_hash": "sha256:5a411899a5e6470d718147ae127847245741d24ed2cebd95836beb7076b367aa",
      "challenge_id": "sac-09038",
      "length": 100,
      "ok": true,
      "work": 1508
    },
    {
      "certificate_hash": "sha256:cac2e014b35f0820534f40371ef3321c1527b639610074e386dce57703610b9e",
      "challenge_id": "sac-09734",
      "length": 100,
      "ok": true,
      "work": 1494
    },
    {
      "certificate_hash": "sha256:77ceb96471f2145f9b164c7189f2272aa11160b5c9638c381296b2e256fa214f",
      "challenge_id": "sac-09910",
      "length": 100,
      "ok": true,
      "work": 1375
    },
    {
      "certificate_hash": "sha256:12bb995639b5851a1c1749dc97b9da0bfc8a23c4937db153caa58e5f05d011d8",
      "challenge_id": "sac-06888",
      "length": 101,
      "ok": true,
      "work": 1400
    },
    {
      "certificate_hash": "sha256:fed4bf5a89c1eca7ad2abe0f9856ffcdeae998b6e10231f3c9ea62556fc13e39",
      "challenge_id": "sac-01323",
      "length": 102,
      "ok": true,
      "work": 1469
    },
    {
      "certificate_hash": "sha256:80d3df08d6eaa96d1b02d759476820a3d0e43304337c31c9c783fb24a7d80f04",
      "challenge_id": "sac-01553",
      "length": 102,
      "ok": true,
      "work": 1438
    },
    {
      "certificate_hash": "sha256:dec9697a1922c7c48f4b3b3bee99b22890d12402d8f634f34beb264c8a8be447",
      "challenge_id": "sac-02623",
      "length": 102,
      "ok": true,
      "work": 1503
    },
    {
      "certificate_hash": "sha256:657fef036750a00e24a4e8e5f65a079a91ec33e7d9272c97de0fd30ca9b3a3f5",
      "challenge_id": "sac-04193",
      "length": 102,
      "ok": true,
      "work": 1408
    },
    {
      "certificate_hash": "sha256:05096b5ca1c803bacf7975caf6336abe3645d36b894dd07808186aa9caca93e9",
      "challenge_id": "sac-05818",
      "length": 102,
      "ok": true,
      "work": 1512
    },
    {
      "certificate_hash": "sha256:7623815f1c30d57d6d819ca80f99572da5f05ff1fe7df183492bee458e8f6ef9",
      "challenge_id": "sac-07854",
      "length": 102,
      "ok": true,
      "work": 1519
    },
    {
      "certificate_hash": "sha256:571952d85dcc3baff4f0f0fa6d8d4372f6718750519fee39b6f8fce0887c58fb",
      "challenge_id": "sac-08630",
      "length": 102,
      "ok": true,
      "work": 1414
    },
    {
      "certificate_hash": "sha256:bcc983fa5db17e25421ab01f2b8cdf51554a4a0b608d87475c35046efdf44218",
      "challenge_id": "sac-00076",
      "length": 103,
      "ok": true,
      "work": 1565
    },
    {
      "certificate_hash": "sha256:cae5cb2fc047148a317cf46c04b908bd18ac6389357b866f2bc0c8dba5e30462",
      "challenge_id": "sac-00674",
      "length": 103,
      "ok": true,
      "work": 1556
    },
    {
      "certificate_hash": "sha256:22ac4cfb2f8a65dc191133b3b472028d7272c8b2e239b1a8a82f7bb421c8abdd",
      "challenge_id": "sac-02665",
      "length": 103,
      "ok": true,
      "work": 1443
    },
    {
      "certificate_hash": "sha256:a9502a73869a67781255cd521929d8cf73ef5e408df0989bb60bc457a5cf729a",
      "challenge_id": "sac-03696",
      "length": 103,
      "ok": true,
      "work": 1413
    },
    {
      "certificate_hash": "sha256:1fc4596ec54bded3260dceb9e102ae111b85f1b7cf0b718baaefd8867cfdd91e",
      "challenge_id": "sac-07667",
      "length": 103,
      "ok": true,
      "work": 1442
    },
    {
      "certificate_hash": "sha256:c778554fbae0f4e3b3a5f7c5be8b519a5cc0541bbc42d6986c0d311b34d81651",
      "challenge_id": "sac-08124",
      "length": 103,
      "ok": true,
      "work": 1588
    },
    {
      "certificate_hash": "sha256:c1ba82288505a0cbd8a647554b6157cd066b48e1ffac966c91f76f35a975470c",
      "challenge_id": "sac-00163",
      "length": 104,
      "ok": true,
      "work": 1532
    },
    {
      "certificate_hash": "sha256:8a141b0da053b1fa64bd760dfa0eb41afb871d6e097c122bea977a514bd06ae6",
      "challenge_id": "sac-06095",
      "length": 104,
      "ok": true,
      "work": 1517
    },
    {
      "certificate_hash": "sha256:9ae16b4df46e1fd756d914588c45296ad7345dd484871e908db2cf4d90743946",
      "challenge_id": "sac-08923",
      "length": 104,
      "ok": true,
      "work": 1487
    },
    {
      "certificate_hash": "sha256:9f1fdb07104c24c5717eeb8ccfed30d37a00825814dbbcfb34fc0d9343a47194",
      "challenge_id": "sac-06123",
      "length": 105,
      "ok": true,
      "work": 1667
    },
    {
      "certificate_hash": "sha256:8d91532274044c3e97e72a964f20a44a6afa136f55160c188e7e4e6f7ea52479",
      "challenge_id": "sac-01944",
      "length": 106,
      "ok": true,
      "work": 1482
    },
    {
      "certificate_hash": "sha256:2dd9d54144658052e2893be19fbdabc486784243bf2f83b45efb19c57314dbfd",
      "challenge_id": "sac-03145",
      "length": 106,
      "ok": true,
      "work": 1410
    },
    {
      "certificate_hash": "sha256:7b643fe7835e72e91e87d6699e3e667fbf707cd787da8d4732d27ad7c94fab39",
      "challenge_id": "sac-05406",
      "length": 106,
      "ok": true,
      "work": 1311
    },
    {
      "certificate_hash": "sha256:1f48375fa3403592c33519308dfdad6ef2a9aef5e21022c1ef847c266334ff3e",
      "challenge_id": "sac-05926",
      "length": 106,
      "ok": true,
      "work": 1528
    },
    {
      "certificate_hash": "sha256:29d856c404f15c5765e6e9a90f61923d6ded157af6484b5dc8b03852b8fc05bd",
      "challenge_id": "sac-07320",
      "length": 106,
      "ok": true,
      "work": 1554
    },
    {
      "certificate_hash": "sha256:3a5c203b116e24aeca125e129d6adb07c086f98da57af5d7ff067129a0a60771",
      "challenge_id": "sac-00862",
      "length": 107,
      "ok": true,
      "work": 1512
    },
    {
      "certificate_hash": "sha256:44e06f3505433c3caeba49497679bd470e8203927daa7a378e4debcd838862d7",
      "challenge_id": "sac-01784",
      "length": 107,
      "ok": true,
      "work": 1514
    },
    {
      "certificate_hash": "sha256:b9bfc90666c9015d9a998505b7ca2b5743ef801f4121af3ce6b6ff78cf1d4940",
      "challenge_id": "sac-02022",
      "length": 107,
      "ok": true,
      "work": 1563
    },
    {
      "certificate_hash": "sha256:282305d96ac3564c3d9ac55b17e93e9f8f9081745c1b1a8f3d7ae6bce1e72a3c",
      "challenge_id": "sac-01626",
      "length": 108,
      "ok": true,
      "work": 1556
    },
    {
      "certificate_hash": "sha256:76188ac100573c71fe4bbd1c725f4c15d10189a4230e00b4e8849fe313325a15",
      "challenge_id": "sac-01736",
      "length": 108,
      "ok": true,
      "work": 1539
    },
    {
      "certificate_hash": "sha256:66c167f932b5225134714cef8b0d3ae6d0635b8c01b1e33bf5005aa182aab39b",
      "challenge_id": "sac-07471",
      "length": 108,
      "ok": true,
      "work": 1697
    },
    {
      "certificate_hash": "sha256:6e21b4bcc07bb442fedad74c398b17140a00d140c07cd6188ca9671096a57991",
      "challenge_id": "sac-08508",
      "length": 108,
      "ok": true,
      "work": 1702
    },
    {
      "certificate_hash": "sha256:b72f4b848c240cd8eb837f4385b968dfd0025a49824d7e43a1c4f338322f239b",
      "challenge_id": "sac-05740",
      "length": 109,
      "ok": true,
      "work": 1470
    },
    {
      "certificate_hash": "sha256:7c3ea43d714707582116e8e3750b3644343c1b6ebe4a190e6976306a05a20571",
      "challenge_id": "sac-00223",
      "length": 110,
      "ok": true,
      "work": 1719
    },
    {
      "certificate_hash": "sha256:d842aaa84af21737f5710c7ed5e928be49d0340cc062ef850740f3c04b05021d",
      "challenge_id": "sac-02372",
      "length": 110,
      "ok": true,
      "work": 1624
    },
    {
      "certificate_hash": "sha256:2ec15bdc442231aa0cf443880aedade9951040cff3a66ced1550fb43919e1f2f",
      "challenge_id": "sac-02881",
      "length": 110,
      "ok": true,
      "work": 1768
    },
    {
      "certificate_hash": "sha256:8da2c60aa59de935c387d2c592a0c13348b5df9492884f2a5dd4183dab27cf18",
      "challenge_id": "sac-04042",
      "length": 110,
      "ok": true,
      "work": 1536
    },
    {
      "certificate_hash": "sha256:487c64f32da725e5a93c9b01f231c4925b72df25060bd1dc637d1b0a79db1eea",
      "challenge_id": "sac-04638",
      "length": 110,
      "ok": true,
      "work": 1614
    },
    {
      "certificate_hash": "sha256:858d6b89bb7e96dc6e73926039fd35a002667528f587357f8737c00050e0987d",
      "challenge_id": "sac-06903",
      "length": 110,
      "ok": true,
      "work": 1681
    },
    {
      "certificate_hash": "sha256:3afd885e33c8caa885681e86b3116564c7e3fd03b34cdce976ec3867dcbc13f5",
      "challenge_id": "sac-03853",
      "length": 111,
      "ok": true,
      "work": 1496
    },
    {
      "certificate_hash": "sha256:747152197d6aa22b8708fab2c3beaad0f297f931c7cafe0ff5717400d09dbb84",
      "challenge_id": "sac-06455",
      "length": 111,
      "ok": true,
      "work": 1769
    },
    {
      "certificate_hash": "sha256:822595aa52e35803717f97d02609286831d7556e77f566a05ab14dada5a5da1e",
      "challenge_id": "sac-00219",
      "length": 113,
      "ok": true,
      "work": 1701
    },
    {
      "certificate_hash": "sha256:00dd226e70b2272b44b196101cd14783d329c7389da442bb5a376db8ad1dd9ec",
      "challenge_id": "sac-00974",
      "length": 113,
      "ok": true,
      "work": 1591
    },
    {
      "certificate_hash": "sha256:ad2530ce86fb12a7188833926bcfd8a49b104ed7732783f2486e30b24542bc69",
      "challenge_id": "sac-03777",
      "length": 113,
      "ok": true,
      "work": 1690
    },
    {
      "certificate_hash": "sha256:8e5caa819dad7747b5544f6afbe6db813138da899426545386b0337824d27670",
      "challenge_id": "sac-05146",
      "length": 113,
      "ok": true,
      "work": 1715
    },
    {
      "certificate_hash": "sha256:6e7d55d7682d8e61256d8e44a5612b7ff5109ad05c99bad5b154ccf21dd58204",
      "challenge_id": "sac-00317",
      "length": 114,
      "ok": true,
      "work": 1632
    },
    {
      "certificate_hash": "sha256:73aca6ab49e4c8c0c777d11bae51ca351e6cbd9016b3e2f05f0b8254b4442c43",
      "challenge_id": "sac-00828",
      "length": 114,
      "ok": true,
      "work": 1733
    },
    {
      "certificate_hash": "sha256:8e098504d3dc578a722bd693539e92fa204f09a506aeb898067020dfdd9fde45",
      "challenge_id": "sac-01818",
      "length": 114,
      "ok": true,
      "work": 1632
    },
    {
      "certificate_hash": "sha256:8944ab6b559924c3c4fba34aaef37e55e0a9c9399b89044141cc1dc364185155",
      "challenge_id": "sac-02440",
      "length": 114,
      "ok": true,
      "work": 1559
    },
    {
      "certificate_hash": "sha256:9165d0c9d2a0d7fdde007e5e580b2e787105f406ad16ba873809d6ce6fd54845",
      "challenge_id": "sac-02861",
      "length": 114,
      "ok": true,
      "work": 1748
    },
    {
      "certificate_hash": "sha256:a1d452a99da948fe03035a664c72b397b20cab32926b6ddd2165f85d99d365f6",
      "challenge_id": "sac-06793",
      "length": 114,
      "ok": true,
      "work": 1727
    },
    {
      "certificate_hash": "sha256:cbd23e563156b648ded3cb361b145f95960b445c17f3477f4b1c0956a5d5d66b",
      "challenge_id": "sac-08106",
      "length": 114,
      "ok": true,
      "work": 1612
    },
    {
      "certificate_hash": "sha256:9ef16d302117afd6a4669056c63a8e4853126aa2eb60723a82059ed7bdbfc35a",
      "challenge_id": "sac-00673",
      "length": 115,
      "ok": true,
      "work": 1710
    },
    {
      "certificate_hash": "sha256:b93dc78b13918ccff12c83dc3d118229ec03255b2d11b855ce024ce1ee782b85",
      "challenge_id": "sac-01075",
      "length": 115,
      "ok": true,
      "work": 1762
    },
    {
      "certificate_hash": "sha256:803b0160195ba03cbe6db00262727b4e47a5b38616c930494186d7740463b147",
      "challenge_id": "sac-07701",
      "length": 115,
      "ok": true,
      "work": 1805
    },
    {
      "certificate_hash": "sha256:9a26ea45e73a070637b56b186e3fb8ba9c12bc23800010f97db1637668899fce",
      "challenge_id": "sac-04624",
      "length": 116,
      "ok": true,
      "work": 1766
    },
    {
      "certificate_hash": "sha256:7de0ba924281788a6c5722ff6f5f7fb49d16bcf07b397a0aa10cb936035c34cc",
      "challenge_id": "sac-07055",
      "length": 116,
      "ok": true,
      "work": 1932
    },
    {
      "certificate_hash": "sha256:0391b3e97f65341eb4f1985ee714a0136e3a196ab633fcc5edde7cfad4c64940",
      "challenge_id": "sac-00331",
      "length": 117,
      "ok": true,
      "work": 1758
    },
    {
      "certificate_hash": "sha256:bb159217bf2a2ddbf7fa479283f9a1cf859223542b99249b75f3f6ed60f67601",
      "challenge_id": "sac-04202",
      "length": 117,
      "ok": true,
      "work": 1834
    },
    {
      "certificate_hash": "sha256:6ccd17eda9894a698238aea843ad6f22b41f8f5ba0a4db7617fa5a94a277c8d5",
      "challenge_id": "sac-09218",
      "length": 117,
      "ok": true,
      "work": 1755
    },
    {
      "certificate_hash": "sha256:5f665a7fbf8a03e97792c4fe13a9e30ab49e8d820da0afe641d8ec48dfed1da8",
      "challenge_id": "sac-09590",
      "length": 117,
      "ok": true,
      "work": 1785
    },
    {
      "certificate_hash": "sha256:26fa79b6f7d61c67a56f769363a7e08099fc2f7be338de2d61cdd6453c7f0c45",
      "challenge_id": "sac-00221",
      "length": 118,
      "ok": true,
      "work": 1848
    },
    {
      "certificate_hash": "sha256:d1ce4c6fa1191857afb21d5897b4f7039b75708a0da318bddb82a3526b22ae25",
      "challenge_id": "sac-05521",
      "length": 118,
      "ok": true,
      "work": 2124
    },
    {
      "certificate_hash": "sha256:03e6cdc7b5096bee7b817ebd0bc9a95f33acc9b2ebb4eeae9d066fb3a623ed74",
      "challenge_id": "sac-06045",
      "length": 119,
      "ok": true,
      "work": 1746
    },
    {
      "certificate_hash": "sha256:b33527cd8d40946cd31d4e01d34217470cb2ec6763b1216cfc88d82c461732ac",
      "challenge_id": "sac-07788",
      "length": 119,
      "ok": true,
      "work": 1742
    },
    {
      "certificate_hash": "sha256:25fbc9150851b24f9aaaf9723c459a56f9f71a743b6802c96b0a96bb20c300b8",
      "challenge_id": "sac-02637",
      "length": 120,
      "ok": true,
      "work": 1959
    },
    {
      "certificate_hash": "sha256:fcc94a45aa6b10d444b287c01ebe41d6fffb1a3c7040bb414068871e0b4d9f3d",
      "challenge_id": "sac-07068",
      "length": 120,
      "ok": true,
      "work": 1743
    },
    {
      "certificate_hash": "sha256:c5b369c3e03d6252a03c3712a63d7bb0b3eaa4bda5c9764b1b7829be744721ff",
      "challenge_id": "sac-08998",
      "length": 120,
      "ok": true,
      "work": 1743
    },
    {
      "certificate_hash": "sha256:34b2975ffc629a5144fd4a15c1564549cc6a4a5de3984c36b7ca86adda5d5924",
      "challenge_id": "sac-00620",
      "length": 121,
      "ok": true,
      "work": 1942
    },
    {
      "certificate_hash": "sha256:45d4bcd4a5c3c49f83d1a6864971a01fbb5d19c6c8837f265927e7ff3a735afe",
      "challenge_id": "sac-01120",
      "length": 121,
      "ok": true,
      "work": 1942
    },
    {
      "certificate_hash": "sha256:91c5c494ac6963a618bde790c44fbd7d3ca7259668557cb9cb0b863957d44432",
      "challenge_id": "sac-02251",
      "length": 121,
      "ok": true,
      "work": 1903
    },
    {
      "certificate_hash": "sha256:82dd7911887adc80d87836201ec8b1a3372e4d12d44dc6f623648f2f3d179e10",
      "challenge_id": "sac-02512",
      "length": 121,
      "ok": true,
      "work": 1786
    },
    {
      "certificate_hash": "sha256:d9ba118eb939c9c62f8008d329286498171af0510f928d2dc6d48b1326df47cf",
      "challenge_id": "sac-03409",
      "length": 121,
      "ok": true,
      "work": 1745
    },
    {
      "certificate_hash": "sha256:fd1953e59083214b8c18ec009f7eeaa4104eb4386e8982588f068298f0d5efa9",
      "challenge_id": "sac-03465",
      "length": 121,
      "ok": true,
      "work": 2011
    },
    {
      "certificate_hash": "sha256:2d530b16e9dcd7e1ba07cd7442a3e80cc549f8821d64b1f603fc65fb77125b55",
      "challenge_id": "sac-04285",
      "length": 121,
      "ok": true,
      "work": 1810
    },
    {
      "certificate_hash": "sha256:eb42715d4c2ae60d5e8986f8088982e7385143fef72d140b55421dc65b74c4f9",
      "challenge_id": "sac-07091",
      "length": 121,
      "ok": true,
      "work": 1767
    },
    {
      "certificate_hash": "sha256:be595cd8bff51622896635558ddb480198b498abb9f6fbf08e515b3c65ab3c29",
      "challenge_id": "sac-07601",
      "length": 121,
      "ok": true,
      "work": 1845
    },
    {
      "certificate_hash": "sha256:292aaa47eeeb15b8f3a4d18469d7eb90a173a061797082aec8ea61c1b718505e",
      "challenge_id": "sac-09327",
      "length": 121,
      "ok": true,
      "work": 1786
    },
    {
      "certificate_hash": "sha256:71b733f20dbf49778947ad4282e63af33efa53d80aae176c512862b40d27a388",
      "challenge_id": "sac-01270",
      "length": 122,
      "ok": true,
      "work": 1705
    },
    {
      "certificate_hash": "sha256:50bdf323e0b945abaa46c3f630d4f89dab7c73214da2168c5d46b0dd7ecb5da8",
      "challenge_id": "sac-04191",
      "length": 122,
      "ok": true,
      "work": 2362
    },
    {
      "certificate_hash": "sha256:bc95bd6cb107b0a69c8af4f7eee4dd98c84cbdb081dd502a66db57f20af85b85",
      "challenge_id": "sac-04315",
      "length": 122,
      "ok": true,
      "work": 1752
    },
    {
      "certificate_hash": "sha256:4790922603a6785e9db58921cda3f1f4170a9f4ac96036cfb87d36af46cdefcc",
      "challenge_id": "sac-00621",
      "length": 123,
      "ok": true,
      "work": 2042
    },
    {
      "certificate_hash": "sha256:dce3dc4693f5cf76760669b403e4d125e0eec2de6639dc88bcb4f2d87538f7d3",
      "challenge_id": "sac-04051",
      "length": 123,
      "ok": true,
      "work": 1845
    },
    {
      "certificate_hash": "sha256:2f722c336dc146f45788971e1b6c1b262da220b4cc0b47ad20d610628db44d89",
      "challenge_id": "sac-04121",
      "length": 123,
      "ok": true,
      "work": 1760
    },
    {
      "certificate_hash": "sha256:c11f3e822b7fab54d595912eb5ecc2b7cacfda9d6dc4442043f6ca29a4c876f4",
      "challenge_id": "sac-05213",
      "length": 123,
      "ok": true,
      "work": 1955
    },
    {
      "certificate_hash": "sha256:b982cbadf4d1f3bdd92bd5a18beeb43e393ab5721b39f52d5bc7774a0d4d3023",
      "challenge_id": "sac-05260",
      "length": 123,
      "ok": true,
      "work": 1993
    },
    {
      "certificate_hash": "sha256:031b42a1562d1587bb94144f5aa239dac42f84670c8b7e96d3535e34f990beab",
      "challenge_id": "sac-08054",
      "length": 123,
      "ok": true,
      "work": 1836
    },
    {
      "certificate_hash": "sha256:7d36484e9014664871058455a9019900ff5b2ce7ddb5d620abde05ac39ec6c40",
      "challenge_id": "sac-09696",
      "length": 123,
      "ok": true,
      "work": 1817
    },
    {
      "certificate_hash": "sha256:71b59a6cbfbae166ff50a00ab53133c465eb9bb2e061ad1112ce63882f999b21",
      "challenge_id": "sac-04854",
      "length": 124,
      "ok": true,
      "work": 1845
    },
    {
      "certificate_hash": "sha256:c07d6142ab8d9a06a315a59bea1307b1971e93006ba6647cb66591ae01efadb1",
      "challenge_id": "sac-07288",
      "length": 124,
      "ok": true,
      "work": 1817
    },
    {
      "certificate_hash": "sha256:096329abbb63a379259f8b2a9598bddde8f465d33ecc853826cae34e476f171f",
      "challenge_id": "sac-06449",
      "length": 125,
      "ok": true,
      "work": 1790
    },
    {
      "certificate_hash": "sha256:8fd94e3683882869c1f99cf65ae4647ac610c2c8e6139fd7b99769f8ea0a3e84",
      "challenge_id": "sac-00058",
      "length": 126,
      "ok": true,
      "work": 2009
    },
    {
      "certificate_hash": "sha256:8673f9a6ab8b1a576202dc9fcc57fbf5ce2e80147f5e8cf8a27c9c9b28abe794",
      "challenge_id": "sac-01200",
      "length": 126,
      "ok": true,
      "work": 1908
    },
    {
      "certificate_hash": "sha256:6835201f1d7a6818ac0294dc4d60c383aacd90cb2dde616de3289596f4c0fdfc",
      "challenge_id": "sac-05129",
      "length": 126,
      "ok": true,
      "work": 1898
    },
    {
      "certificate_hash": "sha256:42299728d02ef61c8fbbdb4202100384593b8f462bbcad4de22f05d647c8c496",
      "challenge_id": "sac-06175",
      "length": 126,
      "ok": true,
      "work": 2104
    },
    {
      "certificate_hash": "sha256:f98199242650b0bbe85f8fe8f6c6f3740f96010c5bb55cbd177ff09c442bdcd3",
      "challenge_id": "sac-06432",
      "length": 126,
      "ok": true,
      "work": 1897
    },
    {
      "certificate_hash": "sha256:e553ea151afdc62fd6a41ced2b7e9119e80b3ce283f8328ef331eda3a4d1e02b",
      "challenge_id": "sac-09311",
      "length": 126,
      "ok": true,
      "work": 2138
    },
    {
      "certificate_hash": "sha256:a6c258b30849f7ab860fcc75ea08396b8310951067977668c9ed6715e82a6af3",
      "challenge_id": "sac-00545",
      "length": 127,
      "ok": true,
      "work": 2025
    },
    {
      "certificate_hash": "sha256:4c65fb1424b51a7b3b0638722ed29a231f8274b7283c9cc5d8797f5093d6b2cc",
      "challenge_id": "sac-01077",
      "length": 127,
      "ok": true,
      "work": 1767
    },
    {
      "certificate_hash": "sha256:bcd65f39686cd0d490a4c99675e0dfd889695b0487f055554ec22613ee195ba7",
      "challenge_id": "sac-01301",
      "length": 127,
      "ok": true,
      "work": 1954
    },
    {
      "certificate_hash": "sha256:cfa559a7d2941fe721bb1d67036327fc1360bafaccd5ae3c8f5e56f811da7878",
      "challenge_id": "sac-04603",
      "length": 127,
      "ok": true,
      "work": 2166
    },
    {
      "certificate_hash": "sha256:e0ccdffdef7ae145f501d0b4de80225b38edbd0c6a4b056ce0f24e496a79e84d",
      "challenge_id": "sac-06105",
      "length": 127,
      "ok": true,
      "work": 1873
    },
    {
      "certificate_hash": "sha256:513d627e9257f7812c99e897b3fce55094f3a21dd2f2bb955e7e624a711ca74d",
      "challenge_id": "sac-06607",
      "length": 127,
      "ok": true,
      "work": 2000
    },
    {
      "certificate_hash": "sha256:510b2cb4cae710052fd1b2db286dd1dd386c53a1a618dc72561d64b906e699a2",
      "challenge_id": "sac-07897",
      "length": 127,
      "ok": true,
      "work": 1966
    },
    {
      "certificate_hash": "sha256:5dfa408131bcf62091be7e880049807e75fb7683fb9ab33226873a5655c2d0ca",
      "challenge_id": "sac-01974",
      "length": 128,
      "ok": true,
      "work": 1901
    },
    {
      "certificate_hash": "sha256:2ea830d2e3c4296220843d541a13ab385d2fc52ef60cf05f3d93331f99a08916",
      "challenge_id": "sac-02153",
      "length": 128,
      "ok": true,
      "work": 2135
    },
    {
      "certificate_hash": "sha256:cf3dcbab9ba896c78964d4f56ee5a1c0234b3f76e9b23d3144a992ee36e6b89b",
      "challenge_id": "sac-03721",
      "length": 128,
      "ok": true,
      "work": 1973
    },
    {
      "certificate_hash": "sha256:a576b1b707b586e10832631f0e9d785253b162bded4936376bd0a634d5732213",
      "challenge_id": "sac-06040",
      "length": 129,
      "ok": true,
      "work": 1982
    },
    {
      "certificate_hash": "sha256:0f79117a42b699d8d24e5ccb223132df880f37729a4452c4774bf0485abafe45",
      "challenge_id": "sac-07748",
      "length": 129,
      "ok": true,
      "work": 2148
    },
    {
      "certificate_hash": "sha256:a7fec7e212e7939a4f92ef7092748090e9a124561f12a2f3972666778b22a08e",
      "challenge_id": "sac-04319",
      "length": 130,
      "ok": true,
      "work": 1992
    },
    {
      "certificate_hash": "sha256:1f78265b01c16e5438f939f03ffa3f2eac3b0119d6a0187fecac3f76c64945d9",
      "challenge_id": "sac-05214",
      "length": 130,
      "ok": true,
      "work": 1903
    },
    {
      "certificate_hash": "sha256:4928fbf98308ec52f4ab16e22a9b43f1b6f8e8dcfc99cd58c6937e804dbcae8f",
      "challenge_id": "sac-08426",
      "length": 130,
      "ok": true,
      "work": 1977
    },
    {
      "certificate_hash": "sha256:2616a1438c00a922cde594e1e5a1f434d9a3e49bbe4088264dfc07c4534a03d2",
      "challenge_id": "sac-01770",
      "length": 131,
      "ok": true,
      "work": 1721
    },
    {
      "certificate_hash": "sha256:ec14860eed2f83c3acbc6573c360b61e5aa245aa6490470fb858cc53a858daa2",
      "challenge_id": "sac-04127",
      "length": 131,
      "ok": true,
      "work": 2011
    },
    {
      "certificate_hash": "sha256:aa16b0dadab2c3d8cd7af672e0117cd149134394efbc2473a7b7c2ba382bba4c",
      "challenge_id": "sac-04690",
      "length": 132,
      "ok": true,
      "work": 1904
    },
    {
      "certificate_hash": "sha256:2b3044bc0fd366914d3ed20b4c11d1430c74ca427794b23dd51f18276cfa3b4f",
      "challenge_id": "sac-10095",
      "length": 132,
      "ok": true,
      "work": 1924
    },
    {
      "certificate_hash": "sha256:33c2181cbdb4515d01f9670df9659546b53fa375ea624611332d2ef303a943c5",
      "challenge_id": "sac-08382",
      "length": 133,
      "ok": true,
      "work": 1920
    },
    {
      "certificate_hash": "sha256:a3458315cadd0b2b1e45d6544afb4e4ee93063280ed0258276b61a756fb513a5",
      "challenge_id": "sac-00442",
      "length": 134,
      "ok": true,
      "work": 1959
    },
    {
      "certificate_hash": "sha256:053c9ba8637eee0f14f3c5be904fbf4000937891179f75b14f41aa1529c80e95",
      "challenge_id": "sac-00877",
      "length": 134,
      "ok": true,
      "work": 2006
    },
    {
      "certificate_hash": "sha256:796d48101583c9f70de2f977350908be63e37023840733a2d5e6f5073c565da8",
      "challenge_id": "sac-02432",
      "length": 134,
      "ok": true,
      "work": 2294
    },
    {
      "certificate_hash": "sha256:34aff9ec8002cb82894aa19bdf2936553d840f4d3d623eb96d9d28fe8f7faf90",
      "challenge_id": "sac-04647",
      "length": 134,
      "ok": true,
      "work": 2026
    },
    {
      "certificate_hash": "sha256:4ae00e05ec97f43694654e1de3c8b479059f81f85a377e16e230595517e44e4e",
      "challenge_id": "sac-08451",
      "length": 134,
      "ok": true,
      "work": 2096
    },
    {
      "certificate_hash": "sha256:91d86fc3ee7cc4f27d97e114581317c11a12b554692ee69443b148b5b2bc4ce7",
      "challenge_id": "sac-01376",
      "length": 135,
      "ok": true,
      "work": 1991
    },
    {
      "certificate_hash": "sha256:added2f5060233b8747227db11dcb89e5b222e4ffc4e23a71176710933e8259d",
      "challenge_id": "sac-01443",
      "length": 135,
      "ok": true,
      "work": 1780
    },
    {
      "certificate_hash": "sha256:3e77382700dfaba058629ed31faa65d53e3b2dee9fa99058415f18d16361a469",
      "challenge_id": "sac-07031",
      "length": 135,
      "ok": true,
      "work": 2088
    },
    {
      "certificate_hash": "sha256:d1ebceea916d2a4b23619bda6e908cc5aaafad6252ddd354e05cd9605be29cee",
      "challenge_id": "sac-07035",
      "length": 135,
      "ok": true,
      "work": 2007
    },
    {
      "certificate_hash": "sha256:bad38f8a446bcd18152b2571447a9543e90da9a87574e82d9f9645bcd682e6ac",
      "challenge_id": "sac-07481",
      "length": 135,
      "ok": true,
      "work": 2019
    },
    {
      "certificate_hash": "sha256:4cdb7796e8565a5df7498b9ff9dc19f84c5c2bf536a0b2459dfc7f6471d529e0",
      "challenge_id": "sac-02143",
      "length": 136,
      "ok": true,
      "work": 2069
    },
    {
      "certificate_hash": "sha256:258df30534f1cdc9b3cb40b86f9bc88301dc4a9f5bbfe5a972caefa45bae823a",
      "challenge_id": "sac-07386",
      "length": 136,
      "ok": true,
      "work": 2117
    },
    {
      "certificate_hash": "sha256:2bb98d662feb9e997d2c5e385968467db714880e23ea9eac6f01960de3a99e44",
      "challenge_id": "sac-08312",
      "length": 136,
      "ok": true,
      "work": 1988
    },
    {
      "certificate_hash": "sha256:3a4908d491002c3d60c93ed32ddd0f73d2638fb1a7ceaa6a0fbd2d867605229a",
      "challenge_id": "sac-00147",
      "length": 137,
      "ok": true,
      "work": 1787
    },
    {
      "certificate_hash": "sha256:1354df6d781b292c5f68183124c48d3945442e855d37c6ab9d62397e633fecf3",
      "challenge_id": "sac-03694",
      "length": 137,
      "ok": true,
      "work": 2090
    },
    {
      "certificate_hash": "sha256:a4f3cf77f50d47699037564d14ad4b5e2ed7e3e37413b2732592f6516a610ffa",
      "challenge_id": "sac-04383",
      "length": 137,
      "ok": true,
      "work": 2034
    },
    {
      "certificate_hash": "sha256:8f5df6320256a13f00e53e42dcbe07c0352452e560603e8bd0b2cd26240de94c",
      "challenge_id": "sac-04925",
      "length": 137,
      "ok": true,
      "work": 2023
    },
    {
      "certificate_hash": "sha256:c320a20f0eb77ccf8da960f427caf7de713472e486363e17a3bbdb5f4a286e64",
      "challenge_id": "sac-09245",
      "length": 137,
      "ok": true,
      "work": 2024
    },
    {
      "certificate_hash": "sha256:edc3864dc89839a39a3540da720856bc6010b808e36fcc7692ed2bb2f57edb7f",
      "challenge_id": "sac-10107",
      "length": 137,
      "ok": true,
      "work": 2028
    },
    {
      "certificate_hash": "sha256:10523a6ecc8c2df01a927678d83e8af5e1aba51c3b5296ec961bf0b555369dfc",
      "challenge_id": "sac-02079",
      "length": 138,
      "ok": true,
      "work": 1996
    },
    {
      "certificate_hash": "sha256:ef264ba85efb7d7a1193a536daf6033133f35c6ffd9a570ed6650e819be75aaa",
      "challenge_id": "sac-02454",
      "length": 138,
      "ok": true,
      "work": 2434
    },
    {
      "certificate_hash": "sha256:930f44ba0faeca549d79d8a9be2e3051584069bc316bd5f1737089478e324ecd",
      "challenge_id": "sac-02518",
      "length": 138,
      "ok": true,
      "work": 2046
    },
    {
      "certificate_hash": "sha256:418ee41ef45551e23a9a27998cbde3558a3064a9d0be30d4c40125fc5679ddb4",
      "challenge_id": "sac-06015",
      "length": 138,
      "ok": true,
      "work": 2847
    },
    {
      "certificate_hash": "sha256:ad30b1d4a654ceeaef0bc2d35fca9de46a0ef31e8d9072d6bdea567e234c26eb",
      "challenge_id": "sac-04282",
      "length": 139,
      "ok": true,
      "work": 2084
    },
    {
      "certificate_hash": "sha256:e9fe1b77d2cb9d4eabf57f76ab1881587f956913e43b6d07907ccdbce3d643d9",
      "challenge_id": "sac-05003",
      "length": 139,
      "ok": true,
      "work": 2236
    },
    {
      "certificate_hash": "sha256:29435c961b666c841c6986e63974556250243f99c9249d379195c933b56df761",
      "challenge_id": "sac-02200",
      "length": 140,
      "ok": true,
      "work": 2107
    },
    {
      "certificate_hash": "sha256:6a6285feaf7263ac0b13005d1a86f1627953bbde6868ef933fe49a1f882d90b2",
      "challenge_id": "sac-05487",
      "length": 140,
      "ok": true,
      "work": 2223
    },
    {
      "certificate_hash": "sha256:cf0df8c930eb30b240ca956c9b7baff9da3f4be9f91252532e7d1ba53fbd95e1",
      "challenge_id": "sac-08521",
      "length": 140,
      "ok": true,
      "work": 2429
    },
    {
      "certificate_hash": "sha256:3195aa15d92ba97980a3556f1de3cbba50de7afb0925c3f5f3f6503eb208ab4f",
      "challenge_id": "sac-09904",
      "length": 140,
      "ok": true,
      "work": 2151
    },
    {
      "certificate_hash": "sha256:772bfca45f8eb468ea7f8b439196dd985b570969b543db383457a25e4a1d0a71",
      "challenge_id": "sac-00022",
      "length": 141,
      "ok": true,
      "work": 2063
    },
    {
      "certificate_hash": "sha256:093ea8654e3f48c49b9de02df0fa3a74431e0853c68989aac0b4b23af4c5e9b9",
      "challenge_id": "sac-08260",
      "length": 141,
      "ok": true,
      "work": 2206
    },
    {
      "certificate_hash": "sha256:415d4baf7f870b51e1c88021caff7860c928ed19b9d41a21599b9ae06d83ed26",
      "challenge_id": "sac-08376",
      "length": 141,
      "ok": true,
      "work": 2142
    },
    {
      "certificate_hash": "sha256:084ab1c334452305f28bb2a3fad454ab05bade9246a4af1fbe70b3f58f81f26d",
      "challenge_id": "sac-01649",
      "length": 142,
      "ok": true,
      "work": 2211
    },
    {
      "certificate_hash": "sha256:d78c5f3449c481dc5d264f7101e648c04ee970ede74d92273d7f6c35eaf93b6c",
      "challenge_id": "sac-02041",
      "length": 142,
      "ok": true,
      "work": 2192
    },
    {
      "certificate_hash": "sha256:65b1431ed9d48b52719158e5e03016f018253d7ffb61834e874b4be235c3f927",
      "challenge_id": "sac-04627",
      "length": 142,
      "ok": true,
      "work": 2135
    },
    {
      "certificate_hash": "sha256:e2879d6c49ce69daf0580aad4d1bde7cd6ad876a6deb07e64890961b3eeb4147",
      "challenge_id": "sac-05824",
      "length": 142,
      "ok": true,
      "work": 2208
    },
    {
      "certificate_hash": "sha256:75d4c546919086058263986bc22117851d3ffc95c6cda6f72027b1cf63891377",
      "challenge_id": "sac-07528",
      "length": 142,
      "ok": true,
      "work": 2117
    },
    {
      "certificate_hash": "sha256:ea3225e0c93d2f22383abcea156fc508776ab010c97bb60de4f06d12acca4ee5",
      "challenge_id": "sac-07720",
      "length": 142,
      "ok": true,
      "work": 2295
    },
    {
      "certificate_hash": "sha256:f36f58ad81e5618aba0904526ba9d3596fc8e8807db8f7c9512f64887cd7d3c6",
      "challenge_id": "sac-08635",
      "length": 142,
      "ok": true,
      "work": 2144
    },
    {
      "certificate_hash": "sha256:f3d1a6d6bf3bee335c3cfa6c07a622cb99ff2f31d9db7021158924519ef04133",
      "challenge_id": "sac-09176",
      "length": 142,
      "ok": true,
      "work": 2126
    },
    {
      "certificate_hash": "sha256:35140795e3d4ad1d228d67bb8a730d76737e569b0ff1491993720960e5a5da63",
      "challenge_id": "sac-00070",
      "length": 143,
      "ok": true,
      "work": 2277
    },
    {
      "certificate_hash": "sha256:e42760f5360aba6b12a0e748db409a003ff413cb790a60135183602df763294e",
      "challenge_id": "sac-00551",
      "length": 143,
      "ok": true,
      "work": 2231
    },
    {
      "certificate_hash": "sha256:84333aba3c799062dd2f56ca1b2e7be33e54cc6a45313777a6f5f7779cd01b46",
      "challenge_id": "sac-03738",
      "length": 143,
      "ok": true,
      "work": 1969
    },
    {
      "certificate_hash": "sha256:140b7905d9b544cd86699d6fb34b3f41d82158f04efb5116f08b687bc23de15c",
      "challenge_id": "sac-04978",
      "length": 143,
      "ok": true,
      "work": 2262
    },
    {
      "certificate_hash": "sha256:a96c25517d1390622a019a9778eab807de034b24e0372518231614781bd57a52",
      "challenge_id": "sac-06210",
      "length": 143,
      "ok": true,
      "work": 2127
    },
    {
      "certificate_hash": "sha256:d9475b046b52edc1226e38e1cfbe965b7f3e8b873482b011759d0b43701eb636",
      "challenge_id": "sac-06833",
      "length": 143,
      "ok": true,
      "work": 2136
    },
    {
      "certificate_hash": "sha256:3a47b51c31f857caa75db6372a173771b435966df39683ad9c471d91322f64aa",
      "challenge_id": "sac-07633",
      "length": 143,
      "ok": true,
      "work": 2132
    },
    {
      "certificate_hash": "sha256:435a64c9f804bdcfd88ba9a5c148666567b1fa4d52d8fe407fb6b7d9b91cffa1",
      "challenge_id": "sac-09091",
      "length": 143,
      "ok": true,
      "work": 2842
    },
    {
      "certificate_hash": "sha256:7d47ec48f6a6e768c79ccd379a7820cf16a2f86a057edff1db2aedb5c16c2dee",
      "challenge_id": "sac-10045",
      "length": 143,
      "ok": true,
      "work": 2173
    },
    {
      "certificate_hash": "sha256:4c3f832c4cf611184f521273dcd93272a9a79ad1c02d34bab96a1f52738858f4",
      "challenge_id": "sac-09913",
      "length": 144,
      "ok": true,
      "work": 2153
    },
    {
      "certificate_hash": "sha256:c0d8f6582cdd2cc362d9fa1b79e6cc7b184e1bf8337d9784ba8395b60793882e",
      "challenge_id": "sac-06094",
      "length": 145,
      "ok": true,
      "work": 2339
    },
    {
      "certificate_hash": "sha256:6615ef7828ef4d2982226b69435c3a10319f465176d9470d70b89cdb1cf58e46",
      "challenge_id": "sac-06327",
      "length": 145,
      "ok": true,
      "work": 2231
    },
    {
      "certificate_hash": "sha256:8b88bc7fa5febd12975f13409449f9c3a4f8eba99c0971e5af2abdc251b2e51e",
      "challenge_id": "sac-03547",
      "length": 146,
      "ok": true,
      "work": 2315
    },
    {
      "certificate_hash": "sha256:a1e17dae419182b1fb1a05d6bb696f3d4401dbd41de34a2ab06b6039dd171f4f",
      "challenge_id": "sac-05026",
      "length": 146,
      "ok": true,
      "work": 2238
    },
    {
      "certificate_hash": "sha256:6175e67f64fa3a30fe96738b08f89b31d492bcca2db3e1b441b7160d9fb55440",
      "challenge_id": "sac-08533",
      "length": 146,
      "ok": true,
      "work": 2238
    },
    {
      "certificate_hash": "sha256:800e7f789548e9c072a705f92b19acce6ad823d2eedc411defeb1b89d5e02806",
      "challenge_id": "sac-01432",
      "length": 147,
      "ok": true,
      "work": 2225
    },
    {
      "certificate_hash": "sha256:06a2260c7858097df08d57a6cedbcc2ff9fabafaa696c23d01ab612db574f3a5",
      "challenge_id": "sac-02526",
      "length": 147,
      "ok": true,
      "work": 2234
    },
    {
      "certificate_hash": "sha256:722a4865def8b01d2fec1db08a899329eec0de83e2e71d338d040bd1cefca8f6",
      "challenge_id": "sac-03054",
      "length": 147,
      "ok": true,
      "work": 2195
    },
    {
      "certificate_hash": "sha256:272452d69226f8a89ef8575a8c5173fcc850b8e8dc9e75a143de14c13d3753eb",
      "challenge_id": "sac-04164",
      "length": 147,
      "ok": true,
      "work": 2257
    },
    {
      "certificate_hash": "sha256:cb55f514fdd7988dd1ff86c9e72fbc1103e1cdacfcc8356e0fde3ba7bf93725b",
      "challenge_id": "sac-06230",
      "length": 147,
      "ok": true,
      "work": 2445
    },
    {
      "certificate_hash": "sha256:dd7d4df9ec46dc3d961aaa830aec19a7d277e2a74b2521d9c8bdb92d10ea4d79",
      "challenge_id": "sac-06272",
      "length": 147,
      "ok": true,
      "work": 2175
    },
    {
      "certificate_hash": "sha256:6af6887362a66a89fccf250c64e4959d67cb0a9f14a2011a9d06fc9729f70eef",
      "challenge_id": "sac-06935",
      "length": 148,
      "ok": true,
      "work": 2277
    },
    {
      "certificate_hash": "sha256:84df8a524faec55fedaaaa5e0bb1e73ef4d43c6b96d18a5c76f65ed7f660079c",
      "challenge_id": "sac-08516",
      "length": 148,
      "ok": true,
      "work": 2170
    },
    {
      "certificate_hash": "sha256:80c629d5a99e6a8bce146a52d34c375e2693af035bfbd5a49a308a4666bbfe63",
      "challenge_id": "sac-08813",
      "length": 148,
      "ok": true,
      "work": 2213
    },
    {
      "certificate_hash": "sha256:6afcd089bb31deb3ad37e09894f2020f0ea99f9935c1af997fdb88c74ca3596a",
      "challenge_id": "sac-01838",
      "length": 149,
      "ok": true,
      "work": 2198
    },
    {
      "certificate_hash": "sha256:f640e9af87cd8f66d36073500741ae52d48497bbebf288309d73856332dc9966",
      "challenge_id": "sac-02254",
      "length": 149,
      "ok": true,
      "work": 2290
    },
    {
      "certificate_hash": "sha256:909f59e3bb82d70d2b482b4e669d8baf3655f9fe39016d51e37cb5d76008eb34",
      "challenge_id": "sac-04678",
      "length": 149,
      "ok": true,
      "work": 2257
    },
    {
      "certificate_hash": "sha256:247fd1a7ea7d72961ebf9491febd0207edcce0f6e3b6539d4bfdf1955d660f74",
      "challenge_id": "sac-05964",
      "length": 149,
      "ok": true,
      "work": 2366
    },
    {
      "certificate_hash": "sha256:ea3c26d198833cbf11ee7e90d1a4c1c437cbdbfb4690db02901b4c52f803690f",
      "challenge_id": "sac-08705",
      "length": 149,
      "ok": true,
      "work": 2329
    },
    {
      "certificate_hash": "sha256:58e2e316954e07df227cb7046b8cb108022cb5e8607fed9df088c9993da9a9dd",
      "challenge_id": "sac-01216",
      "length": 150,
      "ok": true,
      "work": 2196
    },
    {
      "certificate_hash": "sha256:ea39e90bc4d28764d30ab0c4dc555f3489e69ffc4e7f3e6fe6ed30f5eb1de198",
      "challenge_id": "sac-01833",
      "length": 150,
      "ok": true,
      "work": 2314
    },
    {
      "certificate_hash": "sha256:eaddc602dc47b7a5a7c4647b898dd4b0a484e796e02427127b003bd01fbccfef",
      "challenge_id": "sac-00887",
      "length": 151,
      "ok": true,
      "work": 2295
    },
    {
      "certificate_hash": "sha256:3ef7d65ea2b44a6f4394142dc7f48c85e9dcb552a4b35b3d8b96bc80911a1154",
      "challenge_id": "sac-05821",
      "length": 151,
      "ok": true,
      "work": 2087
    },
    {
      "certificate_hash": "sha256:1746d787e8e41b52ebdb12ba996e3d049f38c740c0e3caa280b788c835a7afd3",
      "challenge_id": "sac-08726",
      "length": 151,
      "ok": true,
      "work": 2251
    },
    {
      "certificate_hash": "sha256:9fec8e08e2e72551a6d56c609fe8fe1a4f2d5c9df8b39e008acb1b1da9d23658",
      "challenge_id": "sac-09034",
      "length": 151,
      "ok": true,
      "work": 2239
    },
    {
      "certificate_hash": "sha256:91e65e498ce437687e116c1c30224b9ba296a62e6478af55e1ef903fd48e0519",
      "challenge_id": "sac-02322",
      "length": 152,
      "ok": true,
      "work": 2154
    },
    {
      "certificate_hash": "sha256:10ad10cdb2317c5669c8069b00592da979d7b3a9ff9d1e4ae0992a75ef06e91a",
      "challenge_id": "sac-02632",
      "length": 152,
      "ok": true,
      "work": 2238
    },
    {
      "certificate_hash": "sha256:3b24809c3885b40331c689fb1ca3b952c2089629ace46029f88a42f53f167db5",
      "challenge_id": "sac-03751",
      "length": 152,
      "ok": true,
      "work": 2322
    },
    {
      "certificate_hash": "sha256:52433b8854fba178d0bead08d9798e7c0dd23ebf068b9cbc7ce05d164b51ceba",
      "challenge_id": "sac-04163",
      "length": 152,
      "ok": true,
      "work": 2248
    },
    {
      "certificate_hash": "sha256:7d7789f2b7300ea212247f047a230ac930b8c169e983e663402abe4ec854cd22",
      "challenge_id": "sac-08309",
      "length": 152,
      "ok": true,
      "work": 2260
    },
    {
      "certificate_hash": "sha256:bfd6b7020a8831b2c73a337169acab1dfc0eb7767091b0b822e91d984fedfc2e",
      "challenge_id": "sac-08433",
      "length": 152,
      "ok": true,
      "work": 2315
    },
    {
      "certificate_hash": "sha256:538dda1696b6357da48031c41ab1a6276615ef762dbf4e04648a108ebba724e5",
      "challenge_id": "sac-09942",
      "length": 152,
      "ok": true,
      "work": 2308
    },
    {
      "certificate_hash": "sha256:75441106cb45fb6c1aac5b26a8cb27b285bea756ce0b6f3266dd87d8cc78d4a5",
      "challenge_id": "sac-06874",
      "length": 153,
      "ok": true,
      "work": 2284
    },
    {
      "certificate_hash": "sha256:17ea6ddc5918ff6893afed6dbd56a06f616c6835893a8a88ecc956f621a8b7e4",
      "challenge_id": "sac-09414",
      "length": 153,
      "ok": true,
      "work": 2297
    },
    {
      "certificate_hash": "sha256:44cbee942955e6d8fe3bb9fd13d325c4a75d3dd1b0b40c7d1853f9bb490c2792",
      "challenge_id": "sac-01337",
      "length": 154,
      "ok": true,
      "work": 2358
    },
    {
      "certificate_hash": "sha256:4f1f9681659320c424515f1e40df5a889792626269c1e5384767160bb7f8c7fe",
      "challenge_id": "sac-01439",
      "length": 154,
      "ok": true,
      "work": 2452
    },
    {
      "certificate_hash": "sha256:7a209e73c7411200d48d805573e175675d4aeec511bdcd95425f97862b5cfb93",
      "challenge_id": "sac-05563",
      "length": 154,
      "ok": true,
      "work": 2399
    },
    {
      "certificate_hash": "sha256:6399ce7d6d87b743a5f094eed33da1c8c15c5cc498bdd00c4a77515733fc2f42",
      "challenge_id": "sac-09293",
      "length": 154,
      "ok": true,
      "work": 2266
    },
    {
      "certificate_hash": "sha256:576829f94c2a74f878a164284e969b3574652289e64f98a9aa941d0a7ec1d733",
      "challenge_id": "sac-02342",
      "length": 155,
      "ok": true,
      "work": 2441
    },
    {
      "certificate_hash": "sha256:60be16458e22d20f8696a7f2114074a7d57e778337d34212f3d78e982bac3453",
      "challenge_id": "sac-04240",
      "length": 155,
      "ok": true,
      "work": 2367
    },
    {
      "certificate_hash": "sha256:e8bc89214bfefab984d37e4b67c0d4f19693f52e7286179343ab052b3af8f066",
      "challenge_id": "sac-04303",
      "length": 155,
      "ok": true,
      "work": 2332
    },
    {
      "certificate_hash": "sha256:a151635ec0b5d163b2ed5cb6a85f9c69239392e44bf2e93879333832bf352a17",
      "challenge_id": "sac-05543",
      "length": 155,
      "ok": true,
      "work": 2399
    },
    {
      "certificate_hash": "sha256:6a681a841e8e3ce01404ec1f9d79e73f0b8005974635210ffcf45d4e6278ead9",
      "challenge_id": "sac-06304",
      "length": 155,
      "ok": true,
      "work": 2398
    },
    {
      "certificate_hash": "sha256:8417cc22875f75e6a927e8aae018369525511cf1d3c6d940ef8bbb5a60c05218",
      "challenge_id": "sac-07219",
      "length": 155,
      "ok": true,
      "work": 2452
    },
    {
      "certificate_hash": "sha256:50bedec0ccdc2b6f6b1cf0d5f04caf44c04d6924995c2d16d746ac5d75c4f6e5",
      "challenge_id": "sac-07817",
      "length": 155,
      "ok": true,
      "work": 2377
    },
    {
      "certificate_hash": "sha256:8a1117d3995e7890d36693b49279e1d3c0f8ad2275fec529219d8137011a3c79",
      "challenge_id": "sac-09993",
      "length": 155,
      "ok": true,
      "work": 2365
    },
    {
      "certificate_hash": "sha256:784fef9ea55369430a23cdefe7fb5b41d9de20bf1ed175f55b2a4898bd6e01a6",
      "challenge_id": "sac-05970",
      "length": 156,
      "ok": true,
      "work": 2429
    },
    {
      "certificate_hash": "sha256:610405dcc9bd6df6d3d7970e22ab2801198011ee407e656505009b8259aa9fc5",
      "challenge_id": "sac-06526",
      "length": 156,
      "ok": true,
      "work": 2384
    },
    {
      "certificate_hash": "sha256:97ed858b5b88f839fbbba54e42c8de5ccfe0182bb294ce8d588c8611e9031940",
      "challenge_id": "sac-06754",
      "length": 156,
      "ok": true,
      "work": 2713
    },
    {
      "certificate_hash": "sha256:7057205e8087a9aed0045b4082e1b63c75ffb841185acdc38dc913973ca04ec8",
      "challenge_id": "sac-06782",
      "length": 156,
      "ok": true,
      "work": 2398
    },
    {
      "certificate_hash": "sha256:7ff7ee013cb29fc24e8c31ef90fe1f96ddb81915b5c8c28dcc354941272ec447",
      "challenge_id": "sac-09173",
      "length": 156,
      "ok": true,
      "work": 2540
    },
    {
      "certificate_hash": "sha256:a97ba75afc6c0c61824f0b87e9028fe15ff639e92c265bd44599809a3165eac2",
      "challenge_id": "sac-09246",
      "length": 156,
      "ok": true,
      "work": 2314
    },
    {
      "certificate_hash": "sha256:cdbfc85954d187ebc4474b196fd5f7a16ee5cfb2c27c92346f893e4e84204d26",
      "challenge_id": "sac-09562",
      "length": 156,
      "ok": true,
      "work": 2502
    },
    {
      "certificate_hash": "sha256:249001d05459e428313a0ab28b8532c740aa297b0ba0e57cf91525ca0824911b",
      "challenge_id": "sac-04438",
      "length": 157,
      "ok": true,
      "work": 2461
    },
    {
      "certificate_hash": "sha256:d594bb2badee40f6ce16a4e6648308bea79a56b32d3d60664e8a7a62a2e1eafc",
      "challenge_id": "sac-07759",
      "length": 157,
      "ok": true,
      "work": 2459
    },
    {
      "certificate_hash": "sha256:d2fb96cbdb632d47b4cb8c004bf63df36e5162881023469d44d96e14ce16a816",
      "challenge_id": "sac-08626",
      "length": 157,
      "ok": true,
      "work": 2368
    },
    {
      "certificate_hash": "sha256:f50682083b1475b8681ef8cc46991dc086b3ef29733c75dcf2f906fed95000bb",
      "challenge_id": "sac-08785",
      "length": 157,
      "ok": true,
      "work": 2425
    },
    {
      "certificate_hash": "sha256:169a5415a7c2182a2b1f60c537d166b3815c801e3b6ee49ad78bf9878678130b",
      "challenge_id": "sac-09647",
      "length": 158,
      "ok": true,
      "work": 2336
    },
    {
      "certificate_hash": "sha256:cdcd4032e704ec5b4eecabb856ebd1e9eb97a8f993ca6005886ce7deb1f6f270",
      "challenge_id": "sac-01091",
      "length": 159,
      "ok": true,
      "work": 2460
    },
    {
      "certificate_hash": "sha256:d1088a15ff206f319b6d1a950a4bd9f432994d7c8156e9fa9e8d93ed52d6827f",
      "challenge_id": "sac-03249",
      "length": 159,
      "ok": true,
      "work": 2545
    },
    {
      "certificate_hash": "sha256:171b22ce6183927ef58d691b7040e78644a99c08fc1ebd0e3429fbe097ba8ea4",
      "challenge_id": "sac-03757",
      "length": 159,
      "ok": true,
      "work": 2457
    },
    {
      "certificate_hash": "sha256:8d30ed5a8542bc93cb0b993df644764e7a6937d2ef5ab63015b7664bdd1a5aa5",
      "challenge_id": "sac-04062",
      "length": 159,
      "ok": true,
      "work": 3028
    },
    {
      "certificate_hash": "sha256:1241e15e134a3e1f825fcdc911390c71608dd7d13671b3a3cb38c3eb8a4c8b75",
      "challenge_id": "sac-00212",
      "length": 160,
      "ok": true,
      "work": 2453
    },
    {
      "certificate_hash": "sha256:c77f3971cd1b6a93fa2a702a85e76f5692f41e2a76a100405c8d99446a092284",
      "challenge_id": "sac-02863",
      "length": 160,
      "ok": true,
      "work": 2445
    },
    {
      "certificate_hash": "sha256:5367748390825480605dc919a9e8f2be33d726eb760e7a706bf4f180ba9e8534",
      "challenge_id": "sac-05686",
      "length": 160,
      "ok": true,
      "work": 2440
    },
    {
      "certificate_hash": "sha256:2a9d0a5d64defeaafae6652689b8fba8633594afcc6bf2d45df946e5aa63f966",
      "challenge_id": "sac-07499",
      "length": 160,
      "ok": true,
      "work": 2508
    },
    {
      "certificate_hash": "sha256:dd78fc6bfad65594d1dca6e8cd36cc8c384157655c0bc89043878a2287a8eaca",
      "challenge_id": "sac-00102",
      "length": 161,
      "ok": true,
      "work": 2467
    },
    {
      "certificate_hash": "sha256:425c4b8ff9106da42e0484b0fa23fb1ee87fe44fe58394cdf359d89cc5c41968",
      "challenge_id": "sac-00832",
      "length": 165,
      "ok": true,
      "work": 2529
    },
    {
      "certificate_hash": "sha256:5774425ac396610d0fbdad71531e99bc1794d9be4a241f2667f2d7a00efd820a",
      "challenge_id": "sac-04963",
      "length": 167,
      "ok": true,
      "work": 2728
    },
    {
      "certificate_hash": "sha256:dc29d3195f55224378b557857a6c97cfd91c99a1a565ce27f0394ff99dcd8c8f",
      "challenge_id": "sac-09695",
      "length": 168,
      "ok": true,
      "work": 2835
    },
    {
      "certificate_hash": "sha256:347eed11a8df44cfb714be50398e82f682532590a7c12b346f778847af270de7",
      "challenge_id": "sac-05128",
      "length": 172,
      "ok": true,
      "work": 2692
    },
    {
      "certificate_hash": "sha256:8167e5e2c888c52f39f5e8df0ce84ea3c6c50d84d985f5f7824c65de883ca46a",
      "challenge_id": "sac-03919",
      "length": 173,
      "ok": true,
      "work": 2320
    },
    {
      "certificate_hash": "sha256:48b8d835cb5b11a7644b8e787f4eab2e2cd769bfe945a15bb8bdb65a624d5c3e",
      "challenge_id": "sac-00732",
      "length": 174,
      "ok": true,
      "work": 2673
    },
    {
      "certificate_hash": "sha256:f674657985b74ba8a95e407c11f385b52e2df6ffb797c48a755225ad88639f7e",
      "challenge_id": "sac-01255",
      "length": 177,
      "ok": true,
      "work": 2703
    },
    {
      "certificate_hash": "sha256:8ac13f9d7dd5778decdee7fa32df78cafb3b9ebde48b028220af2f641e32c583",
      "challenge_id": "sac-04589",
      "length": 177,
      "ok": true,
      "work": 2819
    },
    {
      "certificate_hash": "sha256:e4806c0e35fd4e4c8200f47b7838efd341ad8f4c44109a4304831962bb954eeb",
      "challenge_id": "sac-07821",
      "length": 177,
      "ok": true,
      "work": 2728
    },
    {
      "certificate_hash": "sha256:6df44685a98e4e2f3c950156a61e7fd5c013a7e18226d01b1ba1a863eff3cd0b",
      "challenge_id": "sac-00216",
      "length": 179,
      "ok": true,
      "work": 2763
    },
    {
      "certificate_hash": "sha256:6e74231eb6f252643edce78b9cfc76675f4866f6d276f13297d735a09dabfabd",
      "challenge_id": "sac-07158",
      "length": 179,
      "ok": true,
      "work": 3309
    },
    {
      "certificate_hash": "sha256:3ee24b01ef11891deb48d96bd1922be356729b0960e94bb47eb4d27f34a3ec75",
      "challenge_id": "sac-06424",
      "length": 180,
      "ok": true,
      "work": 2893
    },
    {
      "certificate_hash": "sha256:cc8cb9c8053833718e5e448729fbb3f19952d077ce73523be91fe94b2909fd6a",
      "challenge_id": "sac-06478",
      "length": 181,
      "ok": true,
      "work": 2606
    },
    {
      "certificate_hash": "sha256:7bc48642240290c5d45f98c9c99d4484b75b527ce57cdda08af67c9801a8ea02",
      "challenge_id": "sac-04276",
      "length": 182,
      "ok": true,
      "work": 2589
    },
    {
      "certificate_hash": "sha256:8de8b8359aa17ff0a3863d63ec1ae824df5220c0462c2451cfb982f9086a984a",
      "challenge_id": "sac-09355",
      "length": 182,
      "ok": true,
      "work": 2878
    },
    {
      "certificate_hash": "sha256:801c3542f7c32a8bb395b3a1962536af460055115edb7c59b83e5f4f76d9a587",
      "challenge_id": "sac-06685",
      "length": 185,
      "ok": true,
      "work": 3061
    },
    {
      "certificate_hash": "sha256:dd05766081fe068a8763ba1622866f271a139020f96fed1d174f01afee9c115c",
      "challenge_id": "sac-07439",
      "length": 185,
      "ok": true,
      "work": 2793
    },
    {
      "certificate_hash": "sha256:45127f958bbba730e8ab05b4a50fcb7805a883abca73dd695acf027dac9b6973",
      "challenge_id": "sac-07825",
      "length": 185,
      "ok": true,
      "work": 2960
    },
    {
      "certificate_hash": "sha256:8b5fdfb4bc9aed47dd6e9626b34931f9cdded981bad214092859c40e3a493af8",
      "challenge_id": "sac-06969",
      "length": 186,
      "ok": true,
      "work": 3530
    },
    {
      "certificate_hash": "sha256:f054e0f113a9984ad348f91607aefc1e0bb5f7b80afbc79128e3d7ae20bfbc02",
      "challenge_id": "sac-08323",
      "length": 186,
      "ok": true,
      "work": 2863
    },
    {
      "certificate_hash": "sha256:d89d9f0cb637ecf84f30d5b4b6ea9b83841b9f74cf4a86e4367a245f61896dc5",
      "challenge_id": "sac-00071",
      "length": 188,
      "ok": true,
      "work": 3396
    },
    {
      "certificate_hash": "sha256:ca457910b2c19596ef8b4ef7370390ebddb377a1d2f2345ee668826707781353",
      "challenge_id": "sac-06912",
      "length": 188,
      "ok": true,
      "work": 2883
    },
    {
      "certificate_hash": "sha256:16c80035533c1c037c313f2b583f253b2756abc26825fd1ecc99a40bc5a0eb1d",
      "challenge_id": "sac-08924",
      "length": 192,
      "ok": true,
      "work": 2968
    },
    {
      "certificate_hash": "sha256:ce1ce10eb0c613b1716b862b5459daca5355347a69fad69ce5b239b56e5e0f72",
      "challenge_id": "sac-01479",
      "length": 195,
      "ok": true,
      "work": 2962
    },
    {
      "certificate_hash": "sha256:69f790e8375060e8e7d3af2e3400b124349ad9cfff4f43789728e33ba5cc6d59",
      "challenge_id": "sac-05995",
      "length": 195,
      "ok": true,
      "work": 3044
    },
    {
      "certificate_hash": "sha256:679451303ebbec91e5df9ca2461c0dde89f5a7712bef233e1e1ebdac2fd57b1b",
      "challenge_id": "sac-06323",
      "length": 196,
      "ok": true,
      "work": 2861
    },
    {
      "certificate_hash": "sha256:f7ee6c731749b4743eb41b20047861e3643443d52db7386a2a6efecedea8d053",
      "challenge_id": "sac-01423",
      "length": 197,
      "ok": true,
      "work": 3028
    },
    {
      "certificate_hash": "sha256:d8093d9876ad482b780d642aa5a0db8c6087cd4ea0b99eb48640b64d54f4db4f",
      "challenge_id": "sac-04034",
      "length": 197,
      "ok": true,
      "work": 3012
    },
    {
      "certificate_hash": "sha256:9a6165f1afe4feb325431e8dffcfdb460042ab90905a46879c3758ae653dcc43",
      "challenge_id": "sac-04416",
      "length": 199,
      "ok": true,
      "work": 2917
    },
    {
      "certificate_hash": "sha256:16be4284191a2049faedde304480f8520d0be8bbc95222c380a67f18a858d006",
      "challenge_id": "sac-05275",
      "length": 199,
      "ok": true,
      "work": 2837
    },
    {
      "certificate_hash": "sha256:5216cc8ddd456ad8d4501d511b2bf5c64d1c4ccca32a1b5291b5b8ba8325c2cc",
      "challenge_id": "sac-03150",
      "length": 200,
      "ok": true,
      "work": 3055
    },
    {
      "certificate_hash": "sha256:3226090ac190dd6cb6cfc51269d85b6cf7dbfd753d16b409b3d7ad9f5e072ce1",
      "challenge_id": "sac-09757",
      "length": 202,
      "ok": true,
      "work": 2938
    },
    {
      "certificate_hash": "sha256:bb29467b9cecac05382f42a90e9bb9bddeb64b3be7505279abda0d666a81da83",
      "challenge_id": "sac-09745",
      "length": 205,
      "ok": true,
      "work": 3140
    },
    {
      "certificate_hash": "sha256:189e69c9572b92981011280ab835564b62fae7e09283d228519f27ed9101ea92",
      "challenge_id": "sac-03007",
      "length": 206,
      "ok": true,
      "work": 3031
    },
    {
      "certificate_hash": "sha256:b2bbf3f093a07452976a324669b685659b5bbe98c0a97bc92ad6185318aada2b",
      "challenge_id": "sac-06098",
      "length": 206,
      "ok": true,
      "work": 3256
    },
    {
      "certificate_hash": "sha256:64d6485e36f83a7678aef5d5c55cb3470ef79fdc207f74ce3317f401a3bb4982",
      "challenge_id": "sac-06452",
      "length": 206,
      "ok": true,
      "work": 2913
    },
    {
      "certificate_hash": "sha256:e5591d3943c0503ec5493e0cb27b7ec696bc21a8c8f11e1ff64015bfc90f8851",
      "challenge_id": "sac-00766",
      "length": 207,
      "ok": true,
      "work": 2968
    },
    {
      "certificate_hash": "sha256:504085c595f7e163d524ab4a027741007e665aff47b3d2150704f32dbdd3aa93",
      "challenge_id": "sac-08566",
      "length": 207,
      "ok": true,
      "work": 3288
    },
    {
      "certificate_hash": "sha256:9b886a90909082d96a6b24eb86dfa9f958e6f3801c56210bc616a8df30d423ab",
      "challenge_id": "sac-03519",
      "length": 210,
      "ok": true,
      "work": 3129
    },
    {
      "certificate_hash": "sha256:ff8c864ddd45ca95368f83796008a14f7205a12e1457058f94ec9d28349e3cba",
      "challenge_id": "sac-03173",
      "length": 211,
      "ok": true,
      "work": 3095
    },
    {
      "certificate_hash": "sha256:d4b4e551712097238cd69c4e8396ad7732a34bf4329f64f641314967e7d7a099",
      "challenge_id": "sac-06597",
      "length": 211,
      "ok": true,
      "work": 2847
    },
    {
      "certificate_hash": "sha256:3ab4d04cada5b1233263158250a1303c466059a577d23c5eb6d10e943da75258",
      "challenge_id": "sac-09682",
      "length": 211,
      "ok": true,
      "work": 3069
    },
    {
      "certificate_hash": "sha256:37ed8dcdad27c33985ee47e916945eb37b5500c3f96537302e68806cbf170b98",
      "challenge_id": "sac-00222",
      "length": 213,
      "ok": true,
      "work": 5526
    },
    {
      "certificate_hash": "sha256:c51606a8ddc97a4a0bd83f7782cb2cd76207477d499ce4ce3d395a891602085a",
      "challenge_id": "sac-00516",
      "length": 214,
      "ok": true,
      "work": 3203
    },
    {
      "certificate_hash": "sha256:26bef59c2a1b7980a9cfc1af430fc4af72913acc09c914b073b4912216cae933",
      "challenge_id": "sac-00286",
      "length": 215,
      "ok": true,
      "work": 2928
    },
    {
      "certificate_hash": "sha256:870d72743d3ee972ddf66d266b47c2562c53c05c7f07b4f368de1949dc7696a1",
      "challenge_id": "sac-02331",
      "length": 215,
      "ok": true,
      "work": 3098
    },
    {
      "certificate_hash": "sha256:8fe1e36b074496c705b054776de7b6d005c6ebb36d029df08059e30803ef76fc",
      "challenge_id": "sac-06857",
      "length": 215,
      "ok": true,
      "work": 3340
    },
    {
      "certificate_hash": "sha256:fe235498208a30682395de9f4e38d05b7998e88412cd4f0916f1ab1f0b71b271",
      "challenge_id": "sac-08941",
      "length": 217,
      "ok": true,
      "work": 3349
    },
    {
      "certificate_hash": "sha256:88147d85c71e67f15e098467641feab16d301ef168a7a8b8281d9440c14fd78b",
      "challenge_id": "sac-01961",
      "length": 219,
      "ok": true,
      "work": 3473
    },
    {
      "certificate_hash": "sha256:70f9927d23a948a74574be3d2f15bf7cbe4c391b5caa95c713181eab237e717d",
      "challenge_id": "sac-05259",
      "length": 219,
      "ok": true,
      "work": 3332
    },
    {
      "certificate_hash": "sha256:bdf3d7fd8cdc2b36d7047ff3fc9f941d9ef29c6ddbd68912ca7bdcc6807e1b05",
      "challenge_id": "sac-07691",
      "length": 219,
      "ok": true,
      "work": 3247
    },
    {
      "certificate_hash": "sha256:f84529b5b17ff6444594687b365a0cb6de02386bafe4a8558ebd024692f1d906",
      "challenge_id": "sac-09740",
      "length": 219,
      "ok": true,
      "work": 3799
    },
    {
      "certificate_hash": "sha256:5b6d8825ea08c832bdadd1b88e0b3df3bf1f0b58c72702ccee381620bdf14d3c",
      "challenge_id": "sac-01860",
      "length": 220,
      "ok": true,
      "work": 3662
    },
    {
      "certificate_hash": "sha256:e11dc1b2e822a49f39673932790639a0bbf10414545c5b1db600631f928dffa8",
      "challenge_id": "sac-02243",
      "length": 221,
      "ok": true,
      "work": 3241
    },
    {
      "certificate_hash": "sha256:f8bc396e52fca9a5c0d346d2409a7e7cc1e128358caeab4de8167e968867a2b2",
      "challenge_id": "sac-03539",
      "length": 222,
      "ok": true,
      "work": 3380
    },
    {
      "certificate_hash": "sha256:6d87e24170fb23bf3af4083ecaa765bfb7d8629568a23d5bd3acbbb1dea5564a",
      "challenge_id": "sac-08147",
      "length": 222,
      "ok": true,
      "work": 3314
    },
    {
      "certificate_hash": "sha256:fede57fe51059344a7c2be365e774d5cdb30d906298134ba2c923e8332b4c78a",
      "challenge_id": "sac-06961",
      "length": 223,
      "ok": true,
      "work": 3317
    },
    {
      "certificate_hash": "sha256:bb1e6af61398b24f42579865dffcadb78a66fddb179ffd912c92d9a2629c9bf7",
      "challenge_id": "sac-01543",
      "length": 224,
      "ok": true,
      "work": 3214
    },
    {
      "certificate_hash": "sha256:4d790c0e59a1e93dcceeecd9d4ed6fe0f0b12b1c4de3e4eef06e5fd9dec2f539",
      "challenge_id": "sac-05841",
      "length": 224,
      "ok": true,
      "work": 3504
    },
    {
      "certificate_hash": "sha256:06addd465f6b7e3be2621852955ba7db422071b6c0c6e6c51e7c69289920fae4",
      "challenge_id": "sac-07843",
      "length": 225,
      "ok": true,
      "work": 3504
    },
    {
      "certificate_hash": "sha256:1a68dcf5cebce3f1fe006cd92dc5cbb0d733679977a4ba4e0a2ef743986ef1e9",
      "challenge_id": "sac-09747",
      "length": 225,
      "ok": true,
      "work": 3471
    },
    {
      "certificate_hash": "sha256:d8e43eb31f260bf132dc0f6d9b71f83c7e1ae889b760f6f93f87b033c9671805",
      "challenge_id": "sac-02894",
      "length": 226,
      "ok": true,
      "work": 3509
    },
    {
      "certificate_hash": "sha256:edb7f76a0cff3f9bbec96d0f376f0e9b2f3701720c6aa04ba25e0c21a6fee9e1",
      "challenge_id": "sac-09180",
      "length": 226,
      "ok": true,
      "work": 3498
    },
    {
      "certificate_hash": "sha256:26dd96f2eba2919f1418af464c49469854e53c0664b6436c3029f684a468c1f3",
      "challenge_id": "sac-05775",
      "length": 228,
      "ok": true,
      "work": 3550
    },
    {
      "certificate_hash": "sha256:396b8f24cc1a5a251e397169721a0fffdb61a01ad68f014c24ef49d081cd5465",
      "challenge_id": "sac-00547",
      "length": 229,
      "ok": true,
      "work": 3650
    },
    {
      "certificate_hash": "sha256:e8b75bedfcf43e154c21f0c0c70971237e53ecc949a21436ec57d4b682783d31",
      "challenge_id": "sac-07923",
      "length": 229,
      "ok": true,
      "work": 3601
    },
    {
      "certificate_hash": "sha256:d0e52ddfca76d15a40cba026d841fd39db0367197383be678c94dfa224f711ee",
      "challenge_id": "sac-03652",
      "length": 231,
      "ok": true,
      "work": 3554
    },
    {
      "certificate_hash": "sha256:aa5cb52e94e541e1139d07c93f4b82fe6b2893ebccaace40580a42c2211e2b1a",
      "challenge_id": "sac-04437",
      "length": 231,
      "ok": true,
      "work": 3833
    },
    {
      "certificate_hash": "sha256:1a6ba1834034fbd2c374ee969038bb6e2a579e1fa699c269f5d09f6cbb1a0849",
      "challenge_id": "sac-05327",
      "length": 231,
      "ok": true,
      "work": 3410
    },
    {
      "certificate_hash": "sha256:7ffb4fac3e3360e57039b43d7b1cfc66260a67bfe6fd7a812b28df03241f5660",
      "challenge_id": "sac-07774",
      "length": 231,
      "ok": true,
      "work": 3591
    },
    {
      "certificate_hash": "sha256:ccbe865cb320824e09cfaa0dde9d35ec1c1f81bb1d548690ee9f7dabcdd07239",
      "challenge_id": "sac-04902",
      "length": 232,
      "ok": true,
      "work": 3684
    },
    {
      "certificate_hash": "sha256:6cc119554e43c1cd65bb0961c0cb4a72304b63bafb0107719ae0e5044da821fc",
      "challenge_id": "sac-06311",
      "length": 234,
      "ok": true,
      "work": 3711
    },
    {
      "certificate_hash": "sha256:e358902cd53b36dcdb7874a943b4f67ae5ea2bb19027ad4b5885d9f26a036533",
      "challenge_id": "sac-08151",
      "length": 234,
      "ok": true,
      "work": 3383
    },
    {
      "certificate_hash": "sha256:0cad16ebdd7f8bfcd408e58c52ee95d60e2f74885180a293346b2d1dfe97989e",
      "challenge_id": "sac-08241",
      "length": 234,
      "ok": true,
      "work": 3686
    },
    {
      "certificate_hash": "sha256:e31f285013f0a4506cc1e6bbbbb64c63b11baa0197d3570115b9fd0ebe23a0ee",
      "challenge_id": "sac-05229",
      "length": 235,
      "ok": true,
      "work": 3966
    },
    {
      "certificate_hash": "sha256:b95a71800060c9aac6cc43ff08b0aba936b871cb2615b7fbb99e5b573307f015",
      "challenge_id": "sac-06892",
      "length": 237,
      "ok": true,
      "work": 3785
    },
    {
      "certificate_hash": "sha256:4e5d1936126be280d927f78344ba8abb8bc0d0f4525ef3abe25f99e098933dca",
      "challenge_id": "sac-04094",
      "length": 240,
      "ok": true,
      "work": 4158
    },
    {
      "certificate_hash": "sha256:f28456203767fc1a06d833908b57f39c8c5804aa9a15adcd8f9afc102c8759c2",
      "challenge_id": "sac-05392",
      "length": 240,
      "ok": true,
      "work": 3603
    },
    {
      "certificate_hash": "sha256:84e93e3a2b00945d769f886b849e0e97a3b813339775cf1ef780d0f59800966c",
      "challenge_id": "sac-01058",
      "length": 241,
      "ok": true,
      "work": 3633
    },
    {
      "certificate_hash": "sha256:e4010202faf24bb5c5e9bc35fae5df2a74ea0a739015f9588080ef7556f22dd0",
      "challenge_id": "sac-05149",
      "length": 242,
      "ok": true,
      "work": 4837
    },
    {
      "certificate_hash": "sha256:373775e738cc70ac0ce953b98fac5ea584e3328e8e0e26ca2b11741aa363abba",
      "challenge_id": "sac-06869",
      "length": 247,
      "ok": true,
      "work": 3636
    },
    {
      "certificate_hash": "sha256:04bf2cbcfae1bf7213dc291287e7e50041123aa7ef922371732b75648403695b",
      "challenge_id": "sac-09070",
      "length": 247,
      "ok": true,
      "work": 3518
    },
    {
      "certificate_hash": "sha256:1a029aa8d272e3db5ae4862e4f5217990865787b04404aba84b242bd4c6c60d8",
      "challenge_id": "sac-05124",
      "length": 249,
      "ok": true,
      "work": 3808
    },
    {
      "certificate_hash": "sha256:87fda788768d385c1418748caad13e202a78467dc76a6ea0b5ca83278ef739b2",
      "challenge_id": "sac-07289",
      "length": 249,
      "ok": true,
      "work": 3533
    },
    {
      "certificate_hash": "sha256:89cc69c961d8c6ada68c3fb0e97ea80cf8a72a25c9b3e0a59b1271078855aab5",
      "challenge_id": "sac-00135",
      "length": 250,
      "ok": true,
      "work": 3907
    },
    {
      "certificate_hash": "sha256:4082e994dd3980af1079d16c4f4266cacc4620afda7934dbf9c781194795c020",
      "challenge_id": "sac-06752",
      "length": 250,
      "ok": true,
      "work": 3800
    }
  ]
}
```

## `submission/stable/part-02.txt`

Solution lines: 500. Bytes: 564979. sha256: `728a0ad28172fc0ec316ca7a756f7904165089d3d4ac020191afd5c15b5e9df3`. Exit code: 0.

```json
{
  "accepted": true,
  "results": [
    {
      "certificate_hash": "sha256:e9e9225f40f75ffd8859fdd37f50943c7182e85557cf6ca2e5f2f0cce91eccff",
      "challenge_id": "sac-00182",
      "length": 251,
      "ok": true,
      "work": 3752
    },
    {
      "certificate_hash": "sha256:0d810a5aff73fe834631a8973746ee17d1cc80a0fd7b0cafc0acc1daa47d3349",
      "challenge_id": "sac-05326",
      "length": 251,
      "ok": true,
      "work": 3883
    },
    {
      "certificate_hash": "sha256:6d6b12f82027b8c85a2a6ca8bc6ba9d3ccdcfc8e163692a4222f6dc4ee7904dc",
      "challenge_id": "sac-08582",
      "length": 251,
      "ok": true,
      "work": 4000
    },
    {
      "certificate_hash": "sha256:7f83f1d683bb5908978382b2b668fe7e3969d4a41f2c4e7006a350bed513bdfa",
      "challenge_id": "sac-09854",
      "length": 253,
      "ok": true,
      "work": 4006
    },
    {
      "certificate_hash": "sha256:8b0b346ef3eaf2fa5c1b1183287329095637d04abf46eed3ada6ec88cc703b51",
      "challenge_id": "sac-03246",
      "length": 254,
      "ok": true,
      "work": 3678
    },
    {
      "certificate_hash": "sha256:2637d1c7059eaedc5f1b5311a62650eac584872f2ac71dbbc1a3a2fe99514180",
      "challenge_id": "sac-08727",
      "length": 255,
      "ok": true,
      "work": 3670
    },
    {
      "certificate_hash": "sha256:29d085161851438449c49d0f2a293acf0480d1423b685a6f7817a1bd62d57017",
      "challenge_id": "sac-04237",
      "length": 257,
      "ok": true,
      "work": 3933
    },
    {
      "certificate_hash": "sha256:9a53b7dc393590f164b8ea1e69acd02db245b9acdae7a63fba2e623ee9f214f5",
      "challenge_id": "sac-02909",
      "length": 258,
      "ok": true,
      "work": 3774
    },
    {
      "certificate_hash": "sha256:73893d1b7909971d76b8ad8ea1af161e66d661a68695774253a174636e4ba08c",
      "challenge_id": "sac-02253",
      "length": 260,
      "ok": true,
      "work": 4131
    },
    {
      "certificate_hash": "sha256:77e06ae5d1fda6e517f6bf73555f9a14fee67f582d26e915d8a0c248098f73d3",
      "challenge_id": "sac-00233",
      "length": 261,
      "ok": true,
      "work": 4731
    },
    {
      "certificate_hash": "sha256:580801f0fb7dbec937c5fc55b6a02c3fdd6e7abc6e3180cadd258086cb382e94",
      "challenge_id": "sac-06122",
      "length": 264,
      "ok": true,
      "work": 3633
    },
    {
      "certificate_hash": "sha256:331709adb11814b21ac269e5f5cb6d1421ab09f910534c10338383ff6afc5eac",
      "challenge_id": "sac-00383",
      "length": 266,
      "ok": true,
      "work": 4427
    },
    {
      "certificate_hash": "sha256:0d8e3d65d63c2fb283ad0073d2fc45d0cbb99c25cd51a53a4d256631ef8a7f9d",
      "challenge_id": "sac-06476",
      "length": 266,
      "ok": true,
      "work": 3971
    },
    {
      "certificate_hash": "sha256:b7e5a0a45a1ba3213adf2564c792685661f77974db1ee1977f6a413ef5b65f88",
      "challenge_id": "sac-06281",
      "length": 267,
      "ok": true,
      "work": 4249
    },
    {
      "certificate_hash": "sha256:3732d35d1121b27be228e0ada02f71cbe2990e23548c70f924ccf6b38ed09957",
      "challenge_id": "sac-08929",
      "length": 267,
      "ok": true,
      "work": 4240
    },
    {
      "certificate_hash": "sha256:2898980e3723682ee405998c34e23cd15dc0deb59974dc5104d3e584305ad2d7",
      "challenge_id": "sac-04101",
      "length": 268,
      "ok": true,
      "work": 4948
    },
    {
      "certificate_hash": "sha256:52e1256ee9681f6fdbc13f8bfa3678b61cdafded3c50ed6201699f1676fb7415",
      "challenge_id": "sac-01738",
      "length": 269,
      "ok": true,
      "work": 5674
    },
    {
      "certificate_hash": "sha256:95986c1f5baee66a2d92ea8a73383dcf248aad09a8d42589d88148f4e4e9c477",
      "challenge_id": "sac-03562",
      "length": 269,
      "ok": true,
      "work": 3861
    },
    {
      "certificate_hash": "sha256:47def89053064c00504e65fefe576e51ae985e2e29991a1b6206211eb287613d",
      "challenge_id": "sac-06178",
      "length": 271,
      "ok": true,
      "work": 4684
    },
    {
      "certificate_hash": "sha256:33874240f8df1bd6bc8770f4813461e75b4c20911809313f73d7eb4731f8d732",
      "challenge_id": "sac-01031",
      "length": 272,
      "ok": true,
      "work": 5240
    },
    {
      "certificate_hash": "sha256:166d1f1b3fcc7774d94b10e426086b754722cb5009d2426a145d3c9c07a222ea",
      "challenge_id": "sac-04404",
      "length": 275,
      "ok": true,
      "work": 4009
    },
    {
      "certificate_hash": "sha256:6423141f851acbdd847f804c970523c24ee020682cfc831c57e8bb86e1058f2c",
      "challenge_id": "sac-09382",
      "length": 275,
      "ok": true,
      "work": 4375
    },
    {
      "certificate_hash": "sha256:10056c38e634dc23fdd2731d9667b181653fe54ad67269702235d2fbca6881e9",
      "challenge_id": "sac-08343",
      "length": 276,
      "ok": true,
      "work": 4379
    },
    {
      "certificate_hash": "sha256:316b209d8425ad59db1767563df22839813c14bb031941d7db51427dc973bef8",
      "challenge_id": "sac-03533",
      "length": 277,
      "ok": true,
      "work": 4065
    },
    {
      "certificate_hash": "sha256:47a658384619669d02c0bfd112515f74e1f1291c069829faf7a8cfd0841d4b93",
      "challenge_id": "sac-04869",
      "length": 278,
      "ok": true,
      "work": 4426
    },
    {
      "certificate_hash": "sha256:1a430278b4e24f8e59833ba2f69d39345ac7a41ff00afc49681409b3716eb838",
      "challenge_id": "sac-05168",
      "length": 278,
      "ok": true,
      "work": 4417
    },
    {
      "certificate_hash": "sha256:e57bfa55379a180ced36e11cf4a3b3e493e6f3101c1365728a6ed274406abc28",
      "challenge_id": "sac-09406",
      "length": 278,
      "ok": true,
      "work": 4621
    },
    {
      "certificate_hash": "sha256:17a0d2839bf85283cd6131bc8aef4ff8cef512e8df13db69a9f8a8417b5fb65f",
      "challenge_id": "sac-00942",
      "length": 280,
      "ok": true,
      "work": 4060
    },
    {
      "certificate_hash": "sha256:765dd207c5d14c1d9fbd525814fffd43cb012b41e0de03feca81687c46978d0d",
      "challenge_id": "sac-05195",
      "length": 281,
      "ok": true,
      "work": 4361
    },
    {
      "certificate_hash": "sha256:87d43c5fe7c2799f8ab67a46d5e893d9b57367ffe8ccd9b15cbc0eaadd0de64a",
      "challenge_id": "sac-06527",
      "length": 281,
      "ok": true,
      "work": 4027
    },
    {
      "certificate_hash": "sha256:924bca5b41719e1b212340a2f0443314f1e0c9b955595b27855e4e9584c3fc61",
      "challenge_id": "sac-06975",
      "length": 281,
      "ok": true,
      "work": 4198
    },
    {
      "certificate_hash": "sha256:e672a7e5e71c673c6790c642e06460c670e36bf3bab112d5d38811079f9c0cfc",
      "challenge_id": "sac-00356",
      "length": 282,
      "ok": true,
      "work": 4107
    },
    {
      "certificate_hash": "sha256:beb1c2912f91af7e3ef3244746f9d6fa6782517e121facb090c47dbf21262983",
      "challenge_id": "sac-04844",
      "length": 283,
      "ok": true,
      "work": 4050
    },
    {
      "certificate_hash": "sha256:61d5e5d89dc565935032e0b5c80c8394ef614c30e6144e6e77af6237321ae913",
      "challenge_id": "sac-06591",
      "length": 283,
      "ok": true,
      "work": 5787
    },
    {
      "certificate_hash": "sha256:f37286b400848597c3f2035aea19bc6dad08bb790c04fb67b2ed9ec9f458933c",
      "challenge_id": "sac-00042",
      "length": 284,
      "ok": true,
      "work": 4677
    },
    {
      "certificate_hash": "sha256:69cd033a4b423b354325c11d619a7b6d3c77ee2c97dce951202278cf53f5aff9",
      "challenge_id": "sac-04485",
      "length": 285,
      "ok": true,
      "work": 4278
    },
    {
      "certificate_hash": "sha256:7ba9c8c9b3eaf939a51c182caaf0f67de7184c4b4207249f97bd20c516ea47ed",
      "challenge_id": "sac-05281",
      "length": 285,
      "ok": true,
      "work": 4681
    },
    {
      "certificate_hash": "sha256:e01531ccf00e3e0645bdf5975f9211105c6bf60207d9d78db0a89ad52cdb0c03",
      "challenge_id": "sac-01993",
      "length": 288,
      "ok": true,
      "work": 4357
    },
    {
      "certificate_hash": "sha256:1c3c86136077c67690f46a08224b2411d4c8ab3e461c4a2c176646cc522fbfd6",
      "challenge_id": "sac-02673",
      "length": 288,
      "ok": true,
      "work": 4763
    },
    {
      "certificate_hash": "sha256:ebd87245716bfc655acac96218c8f41525c3f3af27c1680d6b60eb55c1a9b4e0",
      "challenge_id": "sac-05086",
      "length": 288,
      "ok": true,
      "work": 5394
    },
    {
      "certificate_hash": "sha256:cd6615aea56e5365586a108315d3418f3fa4d3fd08b9fed88a84ea9031798d62",
      "challenge_id": "sac-05951",
      "length": 289,
      "ok": true,
      "work": 4220
    },
    {
      "certificate_hash": "sha256:63fae4280c568f85f0702eca2bda76c6e7784a18197e7a8132ae6fd2415bf73c",
      "challenge_id": "sac-04583",
      "length": 290,
      "ok": true,
      "work": 4619
    },
    {
      "certificate_hash": "sha256:5737a5c61fb9b02be9150b02ac14a1d2c0391f5215b28857e19488341c23a0ca",
      "challenge_id": "sac-03609",
      "length": 291,
      "ok": true,
      "work": 4936
    },
    {
      "certificate_hash": "sha256:345c1dd3a14b0d961eb5d9c8a282fc367e5eeded805ec27b66ce5eef7dbfd7c4",
      "challenge_id": "sac-01530",
      "length": 292,
      "ok": true,
      "work": 4722
    },
    {
      "certificate_hash": "sha256:938abc15490c1a9e89b1c6f15199ef62c73e4c740cd98cbe055987b6f46bedb1",
      "challenge_id": "sac-02397",
      "length": 292,
      "ok": true,
      "work": 4571
    },
    {
      "certificate_hash": "sha256:e14c79bfc9167e7d90593dd0204a9d2a76462ca8452f2e4150b48050e7a1525f",
      "challenge_id": "sac-01095",
      "length": 293,
      "ok": true,
      "work": 4223
    },
    {
      "certificate_hash": "sha256:75c0846c411d58993111f9e5c750838830ac3a253f16bee5f6f409b0d0034da9",
      "challenge_id": "sac-07564",
      "length": 293,
      "ok": true,
      "work": 4274
    },
    {
      "certificate_hash": "sha256:1b6d233fca6aef29dd55c0296f98ebfaa30430a1eb9ce37564e43025a1d59590",
      "challenge_id": "sac-00980",
      "length": 294,
      "ok": true,
      "work": 4320
    },
    {
      "certificate_hash": "sha256:83ab3acaaaeb9389e8f1aa8f75e657396afd99ebd9c310d9b8d636f024721866",
      "challenge_id": "sac-01848",
      "length": 296,
      "ok": true,
      "work": 4353
    },
    {
      "certificate_hash": "sha256:1948dc60405882ce507e4adde814e1b9152f35b1806c1cfdb0159a70515994b9",
      "challenge_id": "sac-03133",
      "length": 296,
      "ok": true,
      "work": 4424
    },
    {
      "certificate_hash": "sha256:77f34e8bd19e4a71d8e9f25ea9c3353b32b347bcc52a2c4f13043d98f9f15a32",
      "challenge_id": "sac-04798",
      "length": 298,
      "ok": true,
      "work": 4870
    },
    {
      "certificate_hash": "sha256:c91c0cd115342e77e02b998ebef0f1051de840bd9bfd3b4483552dacb8420b0f",
      "challenge_id": "sac-05500",
      "length": 298,
      "ok": true,
      "work": 4591
    },
    {
      "certificate_hash": "sha256:ff0571e4702d88b84675214bb120069c9a7caf4d34dd24e6f3e4eb0dafcc6bc9",
      "challenge_id": "sac-02787",
      "length": 299,
      "ok": true,
      "work": 5150
    },
    {
      "certificate_hash": "sha256:20d3c3797fc5adc831415ad2fe362bd7f0ee494469b950ca241a8aba779d0867",
      "challenge_id": "sac-04946",
      "length": 299,
      "ok": true,
      "work": 4792
    },
    {
      "certificate_hash": "sha256:63df48024716f5bee9eb8c337521736b8f40d68f05ae90ebec901ded0b9c837f",
      "challenge_id": "sac-06236",
      "length": 300,
      "ok": true,
      "work": 4416
    },
    {
      "certificate_hash": "sha256:f1d8e926cdf461fb5aa6376874417e9969892dec0d911a0086226bfa927137a3",
      "challenge_id": "sac-06019",
      "length": 301,
      "ok": true,
      "work": 5391
    },
    {
      "certificate_hash": "sha256:cbe75005251ede1433cf843a65661592bb697cf41199d819da143a5446354a08",
      "challenge_id": "sac-06183",
      "length": 301,
      "ok": true,
      "work": 4957
    },
    {
      "certificate_hash": "sha256:9f85f77c485bac2475b2331660969fb34737ace3b2db4bdcbeb8f2d63c760d6a",
      "challenge_id": "sac-05353",
      "length": 304,
      "ok": true,
      "work": 4477
    },
    {
      "certificate_hash": "sha256:ce84689414d6fed9e48d148b6dad5456846a1d1bca1c0ad1667ef4533619ac5b",
      "challenge_id": "sac-04464",
      "length": 306,
      "ok": true,
      "work": 4988
    },
    {
      "certificate_hash": "sha256:c35145bc4749fdee861a80376ba7233b52cc24135eb12ec0cd383d6e6260e0e9",
      "challenge_id": "sac-07648",
      "length": 309,
      "ok": true,
      "work": 5000
    },
    {
      "certificate_hash": "sha256:0b5402a40c65ed92bf2e4f9dcd9a427ef658d1207c161cd2caec780d0a301842",
      "challenge_id": "sac-07853",
      "length": 309,
      "ok": true,
      "work": 5015
    },
    {
      "certificate_hash": "sha256:a719980c516e3ae9fb5fd38cb959b53d56341709641877bb47e6f0afa3364ad9",
      "challenge_id": "sac-09122",
      "length": 309,
      "ok": true,
      "work": 5163
    },
    {
      "certificate_hash": "sha256:5cf0bbf5ad7ce82c42178355e5401a11c91535f05595ae2997c01dae0ca1668d",
      "challenge_id": "sac-01847",
      "length": 310,
      "ok": true,
      "work": 4626
    },
    {
      "certificate_hash": "sha256:6ceeeb8f3a40b176b95bcba3d93cd2204e7afc43b25506fff5811387319e7416",
      "challenge_id": "sac-08174",
      "length": 310,
      "ok": true,
      "work": 4698
    },
    {
      "certificate_hash": "sha256:9a5cbeeb285ade63deeb9fb47daf39e37e17486095600d5b2da17578d136d4b0",
      "challenge_id": "sac-07251",
      "length": 311,
      "ok": true,
      "work": 4867
    },
    {
      "certificate_hash": "sha256:cdcf79100999ef6c46962339c78455479e628d50d2f2704292c90987e578a180",
      "challenge_id": "sac-00083",
      "length": 312,
      "ok": true,
      "work": 4941
    },
    {
      "certificate_hash": "sha256:e0c2083e6e9d94c69dc80872b082f306e3422e91bdff687b06134b965ef1e902",
      "challenge_id": "sac-09177",
      "length": 313,
      "ok": true,
      "work": 5182
    },
    {
      "certificate_hash": "sha256:e51c37d8054e5f4a6a1f90c6c56290e7ef62423498550dc8c9aaccd14a073f30",
      "challenge_id": "sac-03419",
      "length": 314,
      "ok": true,
      "work": 6310
    },
    {
      "certificate_hash": "sha256:9453ecb99afa921262bc72631ac8785fc75c9f694cdcac6725a7cdffd071242f",
      "challenge_id": "sac-07476",
      "length": 314,
      "ok": true,
      "work": 4785
    },
    {
      "certificate_hash": "sha256:e78a3fe1d3ed5915b7c9bb2385a1d53d28e01bb382850de9171edacafac21c98",
      "challenge_id": "sac-09973",
      "length": 314,
      "ok": true,
      "work": 4563
    },
    {
      "certificate_hash": "sha256:253323d1968ed762101e3f8fc31f336c286757f500337965de004b1a281c4138",
      "challenge_id": "sac-02945",
      "length": 318,
      "ok": true,
      "work": 5137
    },
    {
      "certificate_hash": "sha256:3faabd9fe9595712c9876a33295e4412a7663d8c9ae0fb483f9c29e0e41c5edc",
      "challenge_id": "sac-01570",
      "length": 319,
      "ok": true,
      "work": 4757
    },
    {
      "certificate_hash": "sha256:f30b52beed224d2b0498e3d58ff73ec01f88bdb142263fce1bcd683c1e17089e",
      "challenge_id": "sac-00003",
      "length": 321,
      "ok": true,
      "work": 5552
    },
    {
      "certificate_hash": "sha256:071bfdedf1bda65f80ce4ec380f74aef10d668dc7ce82d37d5e463be2a456101",
      "challenge_id": "sac-08756",
      "length": 321,
      "ok": true,
      "work": 4468
    },
    {
      "certificate_hash": "sha256:560386eaeb5d844540ca22727933fd9ff02018d0273e7b2db2ec33de11c7f035",
      "challenge_id": "sac-07269",
      "length": 323,
      "ok": true,
      "work": 4732
    },
    {
      "certificate_hash": "sha256:089734c3f33b21b06ae36869d2edcf508d7cfe4ace39a3f12fa8b6b54ac28e0f",
      "challenge_id": "sac-01722",
      "length": 326,
      "ok": true,
      "work": 5341
    },
    {
      "certificate_hash": "sha256:9808f4082b9a17d59b23e81aa4e78be8c2132c231dedfb0abcc05384fdc1fd20",
      "challenge_id": "sac-04651",
      "length": 326,
      "ok": true,
      "work": 4980
    },
    {
      "certificate_hash": "sha256:82fe8283f01052578aecff735880e324628febeb207581fcfb4cfdb6a44db643",
      "challenge_id": "sac-04696",
      "length": 326,
      "ok": true,
      "work": 5383
    },
    {
      "certificate_hash": "sha256:85adf66feeadda6734a3363114e27a3ad01f2da2ef04765339c694a90c40a96f",
      "challenge_id": "sac-01674",
      "length": 328,
      "ok": true,
      "work": 6083
    },
    {
      "certificate_hash": "sha256:99004cfa3e59286180d26759af858563ebf5b5730886bbb42573bc8193d447aa",
      "challenge_id": "sac-00919",
      "length": 331,
      "ok": true,
      "work": 5192
    },
    {
      "certificate_hash": "sha256:93c1eaf8bcaaf018c94bbd4836bf93b8657d7fa0a1b63506dfcf435537c8134d",
      "challenge_id": "sac-09357",
      "length": 331,
      "ok": true,
      "work": 5149
    },
    {
      "certificate_hash": "sha256:9005a8d67d277c97ebcb0ae308ec682955b14fcee40736a6aa40968de848fd64",
      "challenge_id": "sac-09463",
      "length": 331,
      "ok": true,
      "work": 4900
    },
    {
      "certificate_hash": "sha256:4c13913f0fdb5ee4b59b6b5f5c80fd6227e89abedf1644082645a05442f5d407",
      "challenge_id": "sac-03254",
      "length": 333,
      "ok": true,
      "work": 4980
    },
    {
      "certificate_hash": "sha256:fa16e0115042ea1c9e54fa3a1674c6a2d31d30624df4db26f05deedbe202abb3",
      "challenge_id": "sac-08512",
      "length": 333,
      "ok": true,
      "work": 5064
    },
    {
      "certificate_hash": "sha256:e653243af67e9d4e98fc807947e4389b9daba126d44e6c2148ee10a7e0166652",
      "challenge_id": "sac-09203",
      "length": 334,
      "ok": true,
      "work": 5175
    },
    {
      "certificate_hash": "sha256:a58b67bcd8cc87b3481797d1f53a168fb49be54f2c5e5eae5b96bf5fc762a034",
      "challenge_id": "sac-08363",
      "length": 337,
      "ok": true,
      "work": 5713
    },
    {
      "certificate_hash": "sha256:0733ae571334068087e298a1064f907f628041ce6394df0b4b22d117862023df",
      "challenge_id": "sac-04277",
      "length": 338,
      "ok": true,
      "work": 5569
    },
    {
      "certificate_hash": "sha256:260598fe60283ec11f7c0c0ef10b0cb7a137e6385538de18b42a79142e79635b",
      "challenge_id": "sac-04769",
      "length": 338,
      "ok": true,
      "work": 5212
    },
    {
      "certificate_hash": "sha256:02937928bdc3b9dc5c9f30858318799ab594cdc99da5834bcabcf377bd76f92f",
      "challenge_id": "sac-03061",
      "length": 339,
      "ok": true,
      "work": 5203
    },
    {
      "certificate_hash": "sha256:165c7cca4b2e707314b048513a727b2df2bdb63875f97f206652393ab3ee555f",
      "challenge_id": "sac-03857",
      "length": 339,
      "ok": true,
      "work": 5336
    },
    {
      "certificate_hash": "sha256:c82897c1e24ee01a308f0672a9655ba7b3f6efdc444850fa93e036c281c6535f",
      "challenge_id": "sac-00154",
      "length": 340,
      "ok": true,
      "work": 5868
    },
    {
      "certificate_hash": "sha256:076dfc1989055eb9c20b29381ef5ca0bade30c943901fbbee784da26de3b7337",
      "challenge_id": "sac-03737",
      "length": 341,
      "ok": true,
      "work": 5590
    },
    {
      "certificate_hash": "sha256:470bd240ac6de69ee26bda3a1c839330be3b47491dbdd95efcfe0390b7a8d89a",
      "challenge_id": "sac-05014",
      "length": 343,
      "ok": true,
      "work": 5137
    },
    {
      "certificate_hash": "sha256:2b4da4ac736750d0314bbf2ce20e1c35ea7e8a42b8f9c1d5fab1a07dabfc0022",
      "challenge_id": "sac-08634",
      "length": 343,
      "ok": true,
      "work": 7557
    },
    {
      "certificate_hash": "sha256:9c944a193265e5524e70dd5a3450cc2bdff1870e2bbaaa0ee33dafef54a40f44",
      "challenge_id": "sac-09438",
      "length": 343,
      "ok": true,
      "work": 6250
    },
    {
      "certificate_hash": "sha256:bae40cb903f82d45bfbd76777f73ddb2695241da95246d2177ec4d172b19489c",
      "challenge_id": "sac-09724",
      "length": 343,
      "ok": true,
      "work": 5610
    },
    {
      "certificate_hash": "sha256:892cfb7918db1f6eb748dd0a5e57a5708fe2cb6f59629925d3c2e6fe9e2c32cf",
      "challenge_id": "sac-05973",
      "length": 344,
      "ok": true,
      "work": 5092
    },
    {
      "certificate_hash": "sha256:16abecdc26ce053ff8909af89eb01a46a7f10d5497833a32a7c6a69c01555ee7",
      "challenge_id": "sac-07738",
      "length": 344,
      "ok": true,
      "work": 5205
    },
    {
      "certificate_hash": "sha256:32a8ea10fe659085fe5679dd1c8eba05315a983ddcc437eb83ef7cfea7a4f085",
      "challenge_id": "sac-07501",
      "length": 345,
      "ok": true,
      "work": 5486
    },
    {
      "certificate_hash": "sha256:1c63c81682891bf2ed5365a2de60b186c5e25f488a67eba0674d823869968427",
      "challenge_id": "sac-04353",
      "length": 346,
      "ok": true,
      "work": 5596
    },
    {
      "certificate_hash": "sha256:82636677a83e6a45e89de1c4c16886104ec35a4c624c6bbd1e577b892927962c",
      "challenge_id": "sac-03386",
      "length": 347,
      "ok": true,
      "work": 5121
    },
    {
      "certificate_hash": "sha256:2d5ffba63e02d3f4e8821ef3cc56a3b005cc7403e3643252e84312ac9b07a5f4",
      "challenge_id": "sac-08601",
      "length": 347,
      "ok": true,
      "work": 5879
    },
    {
      "certificate_hash": "sha256:1b9fae678d378b0d3657957cf48c83afcd37a0c58c629676efac9d2c614496ce",
      "challenge_id": "sac-03231",
      "length": 348,
      "ok": true,
      "work": 5736
    },
    {
      "certificate_hash": "sha256:756faaebbeacdd09832e61a6d43f4110fb4c0b0cb8ddd886838c6ed87774917c",
      "challenge_id": "sac-04915",
      "length": 348,
      "ok": true,
      "work": 5525
    },
    {
      "certificate_hash": "sha256:5366dbdc63043b20171954b278d5693500e3918e04817ee077c80657e3dfd7a4",
      "challenge_id": "sac-05717",
      "length": 349,
      "ok": true,
      "work": 5546
    },
    {
      "certificate_hash": "sha256:1a721155861be17a496abdeeb62fc5d43300fc056f917d5347cfc79f669251cc",
      "challenge_id": "sac-03167",
      "length": 350,
      "ok": true,
      "work": 5252
    },
    {
      "certificate_hash": "sha256:5d72a06df4513acf28e66f35d0b845354a1d4345a9082e05263045d985ba5386",
      "challenge_id": "sac-00637",
      "length": 351,
      "ok": true,
      "work": 5581
    },
    {
      "certificate_hash": "sha256:11e9b7f9cc1f4ff145bced5564a9f45a9874ca1ba8bd66277130aa0392c0b8ae",
      "challenge_id": "sac-05907",
      "length": 353,
      "ok": true,
      "work": 5816
    },
    {
      "certificate_hash": "sha256:e569c486090b0feeaca706ad134b6a7abb68481e2f2fda460a41b112bced8292",
      "challenge_id": "sac-06119",
      "length": 353,
      "ok": true,
      "work": 5160
    },
    {
      "certificate_hash": "sha256:5c9d786def8dca11f103bac81eaf5c5175349b8f913a53890fd75dc16238e481",
      "challenge_id": "sac-08197",
      "length": 353,
      "ok": true,
      "work": 5559
    },
    {
      "certificate_hash": "sha256:a489670ddd831c8f9e28652b1b1f53e92da10e91b79606db1e2679574835fbd3",
      "challenge_id": "sac-01004",
      "length": 354,
      "ok": true,
      "work": 6126
    },
    {
      "certificate_hash": "sha256:2220b54d0c09041e9aadfb559ef07fcfb8e201b3a8246f71244a0b0fb7d7a918",
      "challenge_id": "sac-05644",
      "length": 357,
      "ok": true,
      "work": 5869
    },
    {
      "certificate_hash": "sha256:5477a750234e7cb0307549428ece9b753ed6f185c6a4803dc1b27ab950cb9f43",
      "challenge_id": "sac-06034",
      "length": 357,
      "ok": true,
      "work": 5799
    },
    {
      "certificate_hash": "sha256:b8fef1b2dceab218c8730146ce911326c0fbd081f2904c19610a593b79c8d7b1",
      "challenge_id": "sac-07749",
      "length": 357,
      "ok": true,
      "work": 5934
    },
    {
      "certificate_hash": "sha256:e96c0c7baa6e5af7afbeca9eb07a9656ec1496e2b7f4bdf27c5a879c2c826c0a",
      "challenge_id": "sac-00170",
      "length": 358,
      "ok": true,
      "work": 5640
    },
    {
      "certificate_hash": "sha256:96b824947d592e8ecf71d2230a1eca2f045438944a097d7f158170afc31b1eb3",
      "challenge_id": "sac-00871",
      "length": 358,
      "ok": true,
      "work": 5936
    },
    {
      "certificate_hash": "sha256:46ec1dbf6e78fde98b38a8b980678e3993da63e9a45e21bd2946db066d540a54",
      "challenge_id": "sac-03970",
      "length": 358,
      "ok": true,
      "work": 5381
    },
    {
      "certificate_hash": "sha256:de2a3a668aa40b3f9a1f0a0f1213067e9b64933864557ad7b00cacf9199fd59d",
      "challenge_id": "sac-04015",
      "length": 358,
      "ok": true,
      "work": 5922
    },
    {
      "certificate_hash": "sha256:eb224571f008411a21eb3cf105ac2d9b5416dca8594ec0bd29a83479b1a10323",
      "challenge_id": "sac-09997",
      "length": 359,
      "ok": true,
      "work": 6020
    },
    {
      "certificate_hash": "sha256:243fba73e17c45320830e4d7ba1ebf88813ef6fe49074372cb78ad5dee654126",
      "challenge_id": "sac-08651",
      "length": 361,
      "ok": true,
      "work": 5379
    },
    {
      "certificate_hash": "sha256:4a3f598f242514387c5fea63b5a33c27d4e40891fffd9c420955dd0eee74513f",
      "challenge_id": "sac-00683",
      "length": 362,
      "ok": true,
      "work": 5471
    },
    {
      "certificate_hash": "sha256:3cef021ef6ddf39403ccca72a474f66a05ed4c42f7e51a4920d18375f5d47ea8",
      "challenge_id": "sac-08238",
      "length": 362,
      "ok": true,
      "work": 6374
    },
    {
      "certificate_hash": "sha256:57aba24ba57fcbd78d01c863fe8f3b70dfbc55bd88f7ee65da52c90c25c32919",
      "challenge_id": "sac-06285",
      "length": 366,
      "ok": true,
      "work": 5635
    },
    {
      "certificate_hash": "sha256:d9d479b683709c8a8590060b0c83e14d208a41aa6a6f2ccfe068e786ffcc8453",
      "challenge_id": "sac-03227",
      "length": 367,
      "ok": true,
      "work": 6187
    },
    {
      "certificate_hash": "sha256:8bd497bbf58e8eca2db8240023ba1a679678c8e4b09e44269c0e8edb46f30545",
      "challenge_id": "sac-09441",
      "length": 368,
      "ok": true,
      "work": 6119
    },
    {
      "certificate_hash": "sha256:8d9e6edd03cfb8b92a5734100eae3e9b6dbd9cb2b64a5d3dc4c79f00a211b3d1",
      "challenge_id": "sac-00370",
      "length": 369,
      "ok": true,
      "work": 6288
    },
    {
      "certificate_hash": "sha256:7aedd9feed13282aaa42b33574d78f2c382dc7577e8fc5143b023f16ca3798c4",
      "challenge_id": "sac-01713",
      "length": 369,
      "ok": true,
      "work": 6651
    },
    {
      "certificate_hash": "sha256:ec66bad2a0a8a60d10caa513b6c5259e6be46b3ecec6e2c162a76c68751eb939",
      "challenge_id": "sac-02057",
      "length": 370,
      "ok": true,
      "work": 5671
    },
    {
      "certificate_hash": "sha256:6cb03f148d290e5df2659355eca1902958cb19994e3e8d4945b96965876b5eba",
      "challenge_id": "sac-02446",
      "length": 370,
      "ok": true,
      "work": 6001
    },
    {
      "certificate_hash": "sha256:29dbb1e03969b040aad0ffcc3785f6de93a1a7fe9acc2ecba2565dcccef35bbe",
      "challenge_id": "sac-05440",
      "length": 370,
      "ok": true,
      "work": 6514
    },
    {
      "certificate_hash": "sha256:2c46497ff586db3d6815eba07e99834eb478d6f9eaa2e4e035ad90f68d38e2be",
      "challenge_id": "sac-03693",
      "length": 373,
      "ok": true,
      "work": 5711
    },
    {
      "certificate_hash": "sha256:00b51089f8dd248be65f73765c137731446c3077d01ae4e93c9850c065a6e560",
      "challenge_id": "sac-05390",
      "length": 374,
      "ok": true,
      "work": 5997
    },
    {
      "certificate_hash": "sha256:31b0acb034670fd866e8b7933bdbb9c7937ba175e9bdcaaf677e4b6e0319a623",
      "challenge_id": "sac-05571",
      "length": 374,
      "ok": true,
      "work": 6512
    },
    {
      "certificate_hash": "sha256:f8260b630679565bd6566159a95f46a60650ea4e634d000d81caf4c370c7d4c0",
      "challenge_id": "sac-06887",
      "length": 377,
      "ok": true,
      "work": 6336
    },
    {
      "certificate_hash": "sha256:a55dd49df49ed77574cda6208b996b5b18ae3da274941c1096158d67f64d9f68",
      "challenge_id": "sac-09190",
      "length": 378,
      "ok": true,
      "work": 6045
    },
    {
      "certificate_hash": "sha256:2a037cb3db26d010bbe145059257c3d840e607e12d3e392f7b03216c42736d5f",
      "challenge_id": "sac-01673",
      "length": 380,
      "ok": true,
      "work": 6218
    },
    {
      "certificate_hash": "sha256:83397be5b315c7821d87abecb2b9949d017426e8fa292ed43b51cef0b250fe3f",
      "challenge_id": "sac-08729",
      "length": 380,
      "ok": true,
      "work": 6331
    },
    {
      "certificate_hash": "sha256:478c37563996725189d469211f2063f2c10dde087d22fa67e2dcc04e25b0b55d",
      "challenge_id": "sac-00760",
      "length": 381,
      "ok": true,
      "work": 5997
    },
    {
      "certificate_hash": "sha256:299f60d61e9d976c7585b102898bab9eb1de2f82922a0b546356ec67273600e0",
      "challenge_id": "sac-03884",
      "length": 384,
      "ok": true,
      "work": 5937
    },
    {
      "certificate_hash": "sha256:0bda2f6353b60a154cfc54f475a87865fc773efe84fa6af76cc7ce5bc34e8dc0",
      "challenge_id": "sac-01950",
      "length": 385,
      "ok": true,
      "work": 6368
    },
    {
      "certificate_hash": "sha256:03d3dd281ee04724d2824d5a9aaf54e3bbdb670c1d797af7a546aa26828e3161",
      "challenge_id": "sac-00270",
      "length": 386,
      "ok": true,
      "work": 5920
    },
    {
      "certificate_hash": "sha256:d7e0ca9449d81c90c2bb7aa875c14f93e10fb468cc0d51b07f1c7eb343fd2436",
      "challenge_id": "sac-01729",
      "length": 386,
      "ok": true,
      "work": 6061
    },
    {
      "certificate_hash": "sha256:1fc3afb687897d78e2f96dd8711b9c975c46de27166f5b7f62d5ebe7ed930e17",
      "challenge_id": "sac-04120",
      "length": 387,
      "ok": true,
      "work": 6488
    },
    {
      "certificate_hash": "sha256:399c31a6ae5d3063231b740bcb12eb228c5e589e7ffa8c603f37dcbf4aaa8783",
      "challenge_id": "sac-00183",
      "length": 388,
      "ok": true,
      "work": 5894
    },
    {
      "certificate_hash": "sha256:8d3cbae7cd09443e9445cafa2d182b7d65cf0eb0119ac300f66f9b279d4a8e68",
      "challenge_id": "sac-05621",
      "length": 389,
      "ok": true,
      "work": 6590
    },
    {
      "certificate_hash": "sha256:a1cdb26abde8b62bd084da278d2f919ffa7c95c7a0f242a3f20b0fb6c71d16a4",
      "challenge_id": "sac-03795",
      "length": 390,
      "ok": true,
      "work": 6521
    },
    {
      "certificate_hash": "sha256:053acd1956dbade0df8737a33e52b56fe00f1036a6cb98e783c6245490795be5",
      "challenge_id": "sac-01180",
      "length": 391,
      "ok": true,
      "work": 6600
    },
    {
      "certificate_hash": "sha256:b8ae80f542a920e4591fef8e2e32edc86d92b5bae8662d41055e512c03a3cf49",
      "challenge_id": "sac-01919",
      "length": 391,
      "ok": true,
      "work": 6572
    },
    {
      "certificate_hash": "sha256:1a9c4e2bf99ace387fe17e5e51c307986978171a64d4c26eeb1add20ea2499d5",
      "challenge_id": "sac-04863",
      "length": 391,
      "ok": true,
      "work": 6445
    },
    {
      "certificate_hash": "sha256:3358136882a691ce69c81721b4dbaad653d6338829f5eaaeba4310338296742c",
      "challenge_id": "sac-06571",
      "length": 392,
      "ok": true,
      "work": 5953
    },
    {
      "certificate_hash": "sha256:1eaf72b9f4a117f7b1be565f8fa26d0451a5cabfc04d4ff727b643fdc7410380",
      "challenge_id": "sac-04305",
      "length": 393,
      "ok": true,
      "work": 6314
    },
    {
      "certificate_hash": "sha256:96a33fe29d77308aa005442c3f491243b465676dca001af8058714577ab1ca43",
      "challenge_id": "sac-03712",
      "length": 394,
      "ok": true,
      "work": 6021
    },
    {
      "certificate_hash": "sha256:cc7597f8e9758c9e24d02e8bf4f2ba655e6d13642984729a0a59e94c6566720d",
      "challenge_id": "sac-06456",
      "length": 394,
      "ok": true,
      "work": 6645
    },
    {
      "certificate_hash": "sha256:4b94299beb87fd029adeeeadc7ca707981bedf68f2c5feb9cc0db98bd197a7a5",
      "challenge_id": "sac-06906",
      "length": 394,
      "ok": true,
      "work": 6207
    },
    {
      "certificate_hash": "sha256:1ef016db45747fb28167b824925c0b6fdceaabdee146cee4e599958538014da3",
      "challenge_id": "sac-09248",
      "length": 394,
      "ok": true,
      "work": 6518
    },
    {
      "certificate_hash": "sha256:eac1653b969fbd925d7893b45182fbf3c1412430e2d1d8b71756df41c9949e50",
      "challenge_id": "sac-04122",
      "length": 395,
      "ok": true,
      "work": 7136
    },
    {
      "certificate_hash": "sha256:84195d762ee1f9e16c34d5588982a55c34a6161d243df3589cd9460a03aeb328",
      "challenge_id": "sac-05586",
      "length": 395,
      "ok": true,
      "work": 6541
    },
    {
      "certificate_hash": "sha256:d4a4844114bdcb264ed25ed4784758cafd6b3556a0fabefa9d5842f2fb361db2",
      "challenge_id": "sac-07558",
      "length": 395,
      "ok": true,
      "work": 7167
    },
    {
      "certificate_hash": "sha256:cd5162c71b0f35398a5adfb3bd211fe321e92789b4b5c4ed46a2d35e499a640b",
      "challenge_id": "sac-02962",
      "length": 396,
      "ok": true,
      "work": 6195
    },
    {
      "certificate_hash": "sha256:6d6390fadef322fa724568e057cc5f65530e7fbb01b091f4843f65b6058d633c",
      "challenge_id": "sac-04960",
      "length": 397,
      "ok": true,
      "work": 6476
    },
    {
      "certificate_hash": "sha256:dbf815902d1945f3a4a5c7b266e6eaca0382ac79d5255b2fe6a755892171d173",
      "challenge_id": "sac-00400",
      "length": 398,
      "ok": true,
      "work": 6533
    },
    {
      "certificate_hash": "sha256:3925ddf18bfcd9d19c80ee00c8d6677203c9a33a9f7ac5880b112a4f6e88d871",
      "challenge_id": "sac-09372",
      "length": 399,
      "ok": true,
      "work": 6748
    },
    {
      "certificate_hash": "sha256:5771bc82991dc7fde61e555f492098ea1f3d61e29afbcc68cf16ad8fde7cdedf",
      "challenge_id": "sac-01372",
      "length": 403,
      "ok": true,
      "work": 6631
    },
    {
      "certificate_hash": "sha256:237ed028bd33db5dd4942dadeca4c8d41d6797f2eac6e02331a43ba01d652313",
      "challenge_id": "sac-01331",
      "length": 404,
      "ok": true,
      "work": 6894
    },
    {
      "certificate_hash": "sha256:02dd48b914ce1c03e3042da7365576e65c79a1b00e902a8e89228d2d28013c94",
      "challenge_id": "sac-09608",
      "length": 404,
      "ok": true,
      "work": 6132
    },
    {
      "certificate_hash": "sha256:562780b5581c040fd812be068e8e8003e9b1411c4c897d34e787aa01edba729c",
      "challenge_id": "sac-08958",
      "length": 410,
      "ok": true,
      "work": 6480
    },
    {
      "certificate_hash": "sha256:5e696f3ff3d624d00a45800ad4b5c8e34f9c31fab0a270ade405a7749639b371",
      "challenge_id": "sac-01250",
      "length": 411,
      "ok": true,
      "work": 6818
    },
    {
      "certificate_hash": "sha256:a0d9d3925e4be0ca6c625e35ac8412d7fff6205604b0550d894df778fb7fbe7b",
      "challenge_id": "sac-07120",
      "length": 413,
      "ok": true,
      "work": 6847
    },
    {
      "certificate_hash": "sha256:f1cd80f4754b557f5b550604309b909ccf7ebdb49f42bb0427243a27ce77f624",
      "challenge_id": "sac-06188",
      "length": 414,
      "ok": true,
      "work": 6717
    },
    {
      "certificate_hash": "sha256:13ecd0c449d53a08d91c414e8ab36d17883f6288e2e854af84a6b87dca2d14c4",
      "challenge_id": "sac-06763",
      "length": 414,
      "ok": true,
      "work": 6499
    },
    {
      "certificate_hash": "sha256:60625b7f5d44ef04c1348b221297db5044c1464a51514c53c79e565de53c088d",
      "challenge_id": "sac-07892",
      "length": 414,
      "ok": true,
      "work": 6864
    },
    {
      "certificate_hash": "sha256:7950503b6ac310c85e09bca488a6b06f7f2d83b77a7a7b9056406f5402309317",
      "challenge_id": "sac-09929",
      "length": 414,
      "ok": true,
      "work": 6221
    },
    {
      "certificate_hash": "sha256:78e77c471c668059e78e0644770157dff77a05eb2b9db0f14b9950ef61f00e52",
      "challenge_id": "sac-00757",
      "length": 415,
      "ok": true,
      "work": 7490
    },
    {
      "certificate_hash": "sha256:115d0daa5d8ffef4013219b247c747188757edd97a13893a4ca30cecb7d5f156",
      "challenge_id": "sac-03134",
      "length": 415,
      "ok": true,
      "work": 6896
    },
    {
      "certificate_hash": "sha256:851f461690414b58212d06844832478ec96d5a97aa8068bc7dd1bc31c226ac0f",
      "challenge_id": "sac-05088",
      "length": 416,
      "ok": true,
      "work": 6861
    },
    {
      "certificate_hash": "sha256:39e546349ec3950f1698fdbf09033c779288dc067fee245b04fcd4f46445b547",
      "challenge_id": "sac-08616",
      "length": 416,
      "ok": true,
      "work": 7116
    },
    {
      "certificate_hash": "sha256:d00a3af82935096994e143d0b7ba169476f1c1d9b913a3d387cf9596b534f571",
      "challenge_id": "sac-00047",
      "length": 418,
      "ok": true,
      "work": 6605
    },
    {
      "certificate_hash": "sha256:d3cc379b798a51037efcf904e7de1d89371dd3e25999c88e46f2b70a06d53d36",
      "challenge_id": "sac-02289",
      "length": 418,
      "ok": true,
      "work": 7155
    },
    {
      "certificate_hash": "sha256:c9e6eaefa2646aef7a25e0ee468ec7fa5357a0b0d67ec49577669b61c6a2d84f",
      "challenge_id": "sac-05656",
      "length": 418,
      "ok": true,
      "work": 8596
    },
    {
      "certificate_hash": "sha256:706f2bf04309ff79ff1f824124622d740763fca7c4da6793f5794992dc1ca180",
      "challenge_id": "sac-06055",
      "length": 418,
      "ok": true,
      "work": 6929
    },
    {
      "certificate_hash": "sha256:5feb82b7991f4f3ddce5ba43197220a92f6857979df97cdc64d508ff90983517",
      "challenge_id": "sac-06919",
      "length": 418,
      "ok": true,
      "work": 6409
    },
    {
      "certificate_hash": "sha256:c0b82ea49ae6cc7f59612d00032ed5662f959f20d2e45f8aec9fee6f19400877",
      "challenge_id": "sac-09432",
      "length": 418,
      "ok": true,
      "work": 6943
    },
    {
      "certificate_hash": "sha256:8c4c9bbaf4bd83d03de58fb1ac48f0bef3ea798f0c537982566aa9a2d10ddbf3",
      "challenge_id": "sac-04151",
      "length": 419,
      "ok": true,
      "work": 7089
    },
    {
      "certificate_hash": "sha256:5ac1c0ddee5d647f83bb09d7c6a5667e0f2c3d5c6bdc6ddf50f61330d4a29f74",
      "challenge_id": "sac-08832",
      "length": 419,
      "ok": true,
      "work": 6944
    },
    {
      "certificate_hash": "sha256:b3399ebc2202a7660f14cd57ea9136ab63acd537870c68b93cb51cb3992f08ad",
      "challenge_id": "sac-09570",
      "length": 419,
      "ok": true,
      "work": 6528
    },
    {
      "certificate_hash": "sha256:a2d26af42238623ce2c62ed11f95ca4db2b12cb8b254312b8562bb3c8ad5f02c",
      "challenge_id": "sac-01656",
      "length": 423,
      "ok": true,
      "work": 7174
    },
    {
      "certificate_hash": "sha256:2c04c67755c0405feb149aa77bcbc376fb10d558d4cbaa13ca5718125acc14b2",
      "challenge_id": "sac-02105",
      "length": 423,
      "ok": true,
      "work": 7057
    },
    {
      "certificate_hash": "sha256:8dd7f621403ac3483702e551106768fe2a39ab032911488c7d6695326e102b8b",
      "challenge_id": "sac-04459",
      "length": 423,
      "ok": true,
      "work": 6829
    },
    {
      "certificate_hash": "sha256:9f9f07e27c1951b6f1bdc145c84dd4aedd1e1d136a65231e1f52d133ab3af678",
      "challenge_id": "sac-08077",
      "length": 423,
      "ok": true,
      "work": 7981
    },
    {
      "certificate_hash": "sha256:0a36c929622f04fb73024f015dc46afeb4d07882c1f7fa4ffab4b55e8ec5d191",
      "challenge_id": "sac-03095",
      "length": 425,
      "ok": true,
      "work": 7109
    },
    {
      "certificate_hash": "sha256:d42a598b93b20e12593042df73e675d80fd242bd8d4aad0bf41d9972793e5c06",
      "challenge_id": "sac-02345",
      "length": 426,
      "ok": true,
      "work": 6396
    },
    {
      "certificate_hash": "sha256:8824bbe775b0e6b359d26089b012e2be2728476fc97e612947b71cd9cdde3ac7",
      "challenge_id": "sac-04821",
      "length": 426,
      "ok": true,
      "work": 7174
    },
    {
      "certificate_hash": "sha256:779ba4fe5bdfa84225caf27c940cbb14b450948f2bba63144510975da6794b6a",
      "challenge_id": "sac-04879",
      "length": 427,
      "ok": true,
      "work": 7215
    },
    {
      "certificate_hash": "sha256:7c939f408fe3783b60cccffa800cdd5bd17e43da896743aac952d303541a4e46",
      "challenge_id": "sac-06652",
      "length": 427,
      "ok": true,
      "work": 6671
    },
    {
      "certificate_hash": "sha256:b95d86cae7316c17ecd845e083f05aa3115d1fc534bbb48b705d24dd46f59d9a",
      "challenge_id": "sac-09618",
      "length": 427,
      "ok": true,
      "work": 6915
    },
    {
      "certificate_hash": "sha256:bb86e2e59b72b334cc857bcf5c18c50937a3bc107695c71f68fbc41696404790",
      "challenge_id": "sac-04906",
      "length": 428,
      "ok": true,
      "work": 6324
    },
    {
      "certificate_hash": "sha256:8ac1f1799c59fbb73f737fd7909934d7b2527e0be03b0496bcf97a2f5bba8866",
      "challenge_id": "sac-03250",
      "length": 429,
      "ok": true,
      "work": 7293
    },
    {
      "certificate_hash": "sha256:63836a914b0d6fd5e80ea8458c580a8ec67b0073e24e77c8d33ff74ba5744031",
      "challenge_id": "sac-04628",
      "length": 429,
      "ok": true,
      "work": 6280
    },
    {
      "certificate_hash": "sha256:da42860610ec34e7df8581bb43bab858ca303348a31e50a807ba8a3713406434",
      "challenge_id": "sac-02802",
      "length": 430,
      "ok": true,
      "work": 7181
    },
    {
      "certificate_hash": "sha256:bb3603d29a5b9f8a8f512003a691d6f92b273ac665330134b30521a483e84cac",
      "challenge_id": "sac-00664",
      "length": 431,
      "ok": true,
      "work": 6279
    },
    {
      "certificate_hash": "sha256:537e47d1254dfa5c276bf282c63bad9d76213341ee3f46eecf30d56cb323c569",
      "challenge_id": "sac-01564",
      "length": 431,
      "ok": true,
      "work": 7953
    },
    {
      "certificate_hash": "sha256:3c640bce19d1fda772f38b85f5aabcde7cba025c809096442a7b78f60e607dd5",
      "challenge_id": "sac-01971",
      "length": 431,
      "ok": true,
      "work": 6961
    },
    {
      "certificate_hash": "sha256:f646225124f9a2c2b0cdf48cffa07ba19fc2803b0814ff3088afd90f1175cb5b",
      "challenge_id": "sac-07317",
      "length": 431,
      "ok": true,
      "work": 6981
    },
    {
      "certificate_hash": "sha256:8afa142ede04eac7283cc89e2594956541146276255eca129f5927cf630043d0",
      "challenge_id": "sac-06828",
      "length": 432,
      "ok": true,
      "work": 7152
    },
    {
      "certificate_hash": "sha256:79c515d2bfbb44c07b387e1159e0dca4497476f82f9f660cdb688e02274ff17e",
      "challenge_id": "sac-08275",
      "length": 432,
      "ok": true,
      "work": 6683
    },
    {
      "certificate_hash": "sha256:200519400b322a8c5b20ab498dc08cd2612e4d0fcf7783ee95532b1fbf7bb776",
      "challenge_id": "sac-00648",
      "length": 433,
      "ok": true,
      "work": 6766
    },
    {
      "certificate_hash": "sha256:d44d49c0fe7a01897ba970a6f3bfcaaa8e9cbfbecb145fd8344016f15492d020",
      "challenge_id": "sac-05264",
      "length": 433,
      "ok": true,
      "work": 7262
    },
    {
      "certificate_hash": "sha256:8a7d971b4293547d01464b84be6a3d05cb0750b0aa511cc53537f5cc58132d06",
      "challenge_id": "sac-03188",
      "length": 435,
      "ok": true,
      "work": 7286
    },
    {
      "certificate_hash": "sha256:a12f93c79e8668107e6ab1efeb274c9a30cc57130ab163f2d4bea9207f65167b",
      "challenge_id": "sac-07995",
      "length": 435,
      "ok": true,
      "work": 7279
    },
    {
      "certificate_hash": "sha256:830add9111b6db9d6dc8f3045acbbbdd353699511315b9d01ae3bbbdefb7a819",
      "challenge_id": "sac-02472",
      "length": 436,
      "ok": true,
      "work": 7073
    },
    {
      "certificate_hash": "sha256:96281e932806109cea7ac2d60e21f378964285b0aa91cdd85d6a254dab8f4b5b",
      "challenge_id": "sac-01232",
      "length": 437,
      "ok": true,
      "work": 7999
    },
    {
      "certificate_hash": "sha256:bb82eb04253d9fdcd3dbba94cc651d51193ab309aeacda4c746772c45697b262",
      "challenge_id": "sac-08088",
      "length": 437,
      "ok": true,
      "work": 7295
    },
    {
      "certificate_hash": "sha256:46e1442162f82de5fde4a5177d4b9f38aafc94ebf2bd9e3fda20fd24bdbe4bae",
      "challenge_id": "sac-02352",
      "length": 439,
      "ok": true,
      "work": 7457
    },
    {
      "certificate_hash": "sha256:5168c7cc89c08b1a9df2a610ca8ac715f45f727a1e4260ec3c257020f2c68dfe",
      "challenge_id": "sac-06051",
      "length": 441,
      "ok": true,
      "work": 7557
    },
    {
      "certificate_hash": "sha256:1e7833188dcfa65eed4e9b58cfe5a93992c7f97d669ff6c7d43a85989c2442d4",
      "challenge_id": "sac-10020",
      "length": 441,
      "ok": true,
      "work": 6936
    },
    {
      "certificate_hash": "sha256:1bb8b5093a0ac3b7b3d652bb6073f8fed172eeb9af1ab74c44304f8c3df999e4",
      "challenge_id": "sac-00460",
      "length": 444,
      "ok": true,
      "work": 7435
    },
    {
      "certificate_hash": "sha256:610445ce0c731052fc22ec14a48a0e64f9e438cdd46004bca8a4f4277d3e9b26",
      "challenge_id": "sac-05395",
      "length": 445,
      "ok": true,
      "work": 6999
    },
    {
      "certificate_hash": "sha256:9d55d401f14c266f4a4469e5b18d1370c2844e0b2598802059edafbce24a633f",
      "challenge_id": "sac-09375",
      "length": 445,
      "ok": true,
      "work": 7048
    },
    {
      "certificate_hash": "sha256:bee1b8080b4cad00a5debaa8f80d5eb4a2cbc847b46152c0bb45bc30194dbb5a",
      "challenge_id": "sac-00740",
      "length": 446,
      "ok": true,
      "work": 7529
    },
    {
      "certificate_hash": "sha256:790cef55b19bf6e327bfd3ed830f183b84708a3e1095549c5d4f4f3a98730ed4",
      "challenge_id": "sac-02394",
      "length": 447,
      "ok": true,
      "work": 6536
    },
    {
      "certificate_hash": "sha256:a1facb3cda9818475dcdb5cda964ecf35ab114dc39c4cdfc61682599a4822f6e",
      "challenge_id": "sac-02656",
      "length": 449,
      "ok": true,
      "work": 7549
    },
    {
      "certificate_hash": "sha256:3a24857a6d514ebddebd45d07111416d2f2de1edc58ae19b42ee16e243573e56",
      "challenge_id": "sac-04040",
      "length": 449,
      "ok": true,
      "work": 7815
    },
    {
      "certificate_hash": "sha256:48060ed4d30d9d78d2f41d51b4bca94f3bc914ebc5abafaf361c41be8b4307a3",
      "challenge_id": "sac-07215",
      "length": 450,
      "ok": true,
      "work": 7022
    },
    {
      "certificate_hash": "sha256:b64d001576971f321c3b010f883de6ffeb952f77f7d10ea0c8e2628d0c71ffa6",
      "challenge_id": "sac-08674",
      "length": 450,
      "ok": true,
      "work": 7224
    },
    {
      "certificate_hash": "sha256:520c9de2c230bcda0ede6b9453a4d0889bd3abb2261c9b0f554bb924cf1cfb35",
      "challenge_id": "sac-04546",
      "length": 451,
      "ok": true,
      "work": 7818
    },
    {
      "certificate_hash": "sha256:0c8ba2641ebfac63fbd3f48f65862d1167dda781d71da76413a8217ea1da259a",
      "challenge_id": "sac-07875",
      "length": 453,
      "ok": true,
      "work": 7287
    },
    {
      "certificate_hash": "sha256:2c34d0238a6aaa81f7a9b479a3223c82f0de17bbbbaef9aa6944b81999f56f82",
      "challenge_id": "sac-08011",
      "length": 454,
      "ok": true,
      "work": 7684
    },
    {
      "certificate_hash": "sha256:ec149bc67c4cf8debb4100033da7b01df0f2eedbbbf473bfb85f0bef18254d67",
      "challenge_id": "sac-04199",
      "length": 456,
      "ok": true,
      "work": 7415
    },
    {
      "certificate_hash": "sha256:aeca8e99982b77c604600b8fe9b8fd5c766a357b68bc61a714711a3d3cb758d6",
      "challenge_id": "sac-09200",
      "length": 456,
      "ok": true,
      "work": 7617
    },
    {
      "certificate_hash": "sha256:799b601ee68b82c4f92fbb6e7dd9299118b232e2dba8f7414371b6da4ebae0cc",
      "challenge_id": "sac-00513",
      "length": 458,
      "ok": true,
      "work": 6831
    },
    {
      "certificate_hash": "sha256:12aa493fbf7fa73e6e4a0816d25cca180b04f82ed7dc7506a0f231d0bf763ae8",
      "challenge_id": "sac-02904",
      "length": 458,
      "ok": true,
      "work": 6865
    },
    {
      "certificate_hash": "sha256:02ea1a0679167a03ea303e33b811102dca9d3b174f8b56b742902362c9721c82",
      "challenge_id": "sac-07387",
      "length": 459,
      "ok": true,
      "work": 7730
    },
    {
      "certificate_hash": "sha256:2a748457fea19ca57516038e221e0d17269261ab53897af85a787bcdf363752d",
      "challenge_id": "sac-07463",
      "length": 460,
      "ok": true,
      "work": 7671
    },
    {
      "certificate_hash": "sha256:91547ba3e1223dba8d25ddb27f2bf76ccb3400d9a312d908e12d2db2091054a2",
      "challenge_id": "sac-02235",
      "length": 461,
      "ok": true,
      "work": 8076
    },
    {
      "certificate_hash": "sha256:3e8be2f6d76064a41eb561fbe2d5e474101d9eb823904229f6c6825eb8ccb69a",
      "challenge_id": "sac-08310",
      "length": 461,
      "ok": true,
      "work": 7716
    },
    {
      "certificate_hash": "sha256:69b372b4c4578c2480621ae9a755194173e10ceb55651ff3a5b79d43cabb146e",
      "challenge_id": "sac-00261",
      "length": 462,
      "ok": true,
      "work": 6906
    },
    {
      "certificate_hash": "sha256:b542f36d06c2556de6b6a61f101b6677dbc6efa8e0f33e0e95429b8ae0e7a281",
      "challenge_id": "sac-00552",
      "length": 462,
      "ok": true,
      "work": 7723
    },
    {
      "certificate_hash": "sha256:2889fa9ec1012f4f2e69dd947ad00e7e131876bbda64ab0f9cacccc5dc14bf10",
      "challenge_id": "sac-05891",
      "length": 462,
      "ok": true,
      "work": 8875
    },
    {
      "certificate_hash": "sha256:bb43d9c141a1091153d2bf319a2a85e381d4556bdc2937bf17e94b991060abbd",
      "challenge_id": "sac-09316",
      "length": 462,
      "ok": true,
      "work": 7745
    },
    {
      "certificate_hash": "sha256:0164a00db0dbf80891c56146138dc0c6b65d4ab59f6e7b3737cd81c1a5e104b4",
      "challenge_id": "sac-02694",
      "length": 463,
      "ok": true,
      "work": 7789
    },
    {
      "certificate_hash": "sha256:ddd855dfdeb15b3dd5387c07efc7ddd4bd4941ccbb1d2f23af665010bfb3efca",
      "challenge_id": "sac-08655",
      "length": 463,
      "ok": true,
      "work": 9336
    },
    {
      "certificate_hash": "sha256:87880f11d755ed8f65d6d07028c7a1104c60d4e2a77c9bbf74a5e91571d28d7a",
      "challenge_id": "sac-04896",
      "length": 464,
      "ok": true,
      "work": 7316
    },
    {
      "certificate_hash": "sha256:e79ac7ed7ed4f77ac0886dd62e6cf61074b758fedf88712544d497279e7d7b26",
      "challenge_id": "sac-08301",
      "length": 465,
      "ok": true,
      "work": 8130
    },
    {
      "certificate_hash": "sha256:68cc4ea6d1ad126092eaddfa827989aa9a7e252f4d5563e17f85b1938ce8efbe",
      "challenge_id": "sac-03457",
      "length": 466,
      "ok": true,
      "work": 7934
    },
    {
      "certificate_hash": "sha256:ce720eff451499f5b9a2579570886b894a638b02f31811113f99c9808837a02c",
      "challenge_id": "sac-01652",
      "length": 467,
      "ok": true,
      "work": 7343
    },
    {
      "certificate_hash": "sha256:d4cc0b7e1d9edc1de0911a98e832e398ad20b721f0826816f57827d9c6c322c5",
      "challenge_id": "sac-03388",
      "length": 467,
      "ok": true,
      "work": 7240
    },
    {
      "certificate_hash": "sha256:c4124d091f20b4123c79fefeade3eb9a0e60b3395e7a1f16af642a695e0d3be0",
      "challenge_id": "sac-07045",
      "length": 467,
      "ok": true,
      "work": 8004
    },
    {
      "certificate_hash": "sha256:a6bd16c069d599bdb4086048a98cae27aee98c67408c07f3d81ffb091bb01918",
      "challenge_id": "sac-08581",
      "length": 467,
      "ok": true,
      "work": 6983
    },
    {
      "certificate_hash": "sha256:b7e1e1240e64f9402844c7bfd190d3b3fe5f807796bbd8e14725c133a87fd481",
      "challenge_id": "sac-05246",
      "length": 468,
      "ok": true,
      "work": 7939
    },
    {
      "certificate_hash": "sha256:c9c05c8999d76e1b38942509ebdd2854d319c626e937ecdacd45d7095d38866d",
      "challenge_id": "sac-05257",
      "length": 468,
      "ok": true,
      "work": 8119
    },
    {
      "certificate_hash": "sha256:e312473618c71af9f686d664f9924a6c2ad5a674eb829264b8b2dff6dea8d09c",
      "challenge_id": "sac-03780",
      "length": 469,
      "ok": true,
      "work": 7826
    },
    {
      "certificate_hash": "sha256:8894fdd882e8d073bd08735fb390822fb51cfeab2fe7ec09e8591f1f297c4f5f",
      "challenge_id": "sac-03044",
      "length": 470,
      "ok": true,
      "work": 7912
    },
    {
      "certificate_hash": "sha256:107f615cc7c88f621bb909fe5b4912cf89ec16a38cfd1a5f227abe0834846402",
      "challenge_id": "sac-04875",
      "length": 471,
      "ok": true,
      "work": 7963
    },
    {
      "certificate_hash": "sha256:a4e5aadd8e095ef36101b7abb776ecab333908db896beb39d67377041acb2266",
      "challenge_id": "sac-05573",
      "length": 471,
      "ok": true,
      "work": 9162
    },
    {
      "certificate_hash": "sha256:8dbc3073faea39c57cf68dbdaee64fd0e9a899e8e80377c701ef1ff8aa6f8c93",
      "challenge_id": "sac-05068",
      "length": 472,
      "ok": true,
      "work": 10188
    },
    {
      "certificate_hash": "sha256:7e67fa203c55c631b9921eca6a614388dbe77163dd3522f9f899614e87e06421",
      "challenge_id": "sac-00511",
      "length": 473,
      "ok": true,
      "work": 7942
    },
    {
      "certificate_hash": "sha256:21b01f941f9e0de9684eb44afe13cd54542c8e864f2c73f1a7e9a2ed0be94ae5",
      "challenge_id": "sac-07899",
      "length": 475,
      "ok": true,
      "work": 7633
    },
    {
      "certificate_hash": "sha256:a922aac15e5896435344769cca0273d9cf3864638d383c059511ed325273ddd8",
      "challenge_id": "sac-01929",
      "length": 477,
      "ok": true,
      "work": 8238
    },
    {
      "certificate_hash": "sha256:c060299873404f9065069dd1a8183751621046e5e7958f046e43ce11d934acf8",
      "challenge_id": "sac-06213",
      "length": 478,
      "ok": true,
      "work": 8591
    },
    {
      "certificate_hash": "sha256:575109aa566e6f1e8dbfa70a27b80f6abacf13426104e4449f3ff46aeadcb4f7",
      "challenge_id": "sac-07602",
      "length": 478,
      "ok": true,
      "work": 7845
    },
    {
      "certificate_hash": "sha256:e1b063a8abd3b0a379b22f2cb415715cc291a91bce29d8c7402a805b6824beeb",
      "challenge_id": "sac-07039",
      "length": 480,
      "ok": true,
      "work": 8275
    },
    {
      "certificate_hash": "sha256:0069ddde96d343f448d608f0f19c8e25bd7d8964a1e030f3cdcd2bd1dde25d52",
      "challenge_id": "sac-04989",
      "length": 481,
      "ok": true,
      "work": 8323
    },
    {
      "certificate_hash": "sha256:c24d88030ff12f1c0c55a392d0003c2db8e56e51a7684f139a8480433186f7d3",
      "challenge_id": "sac-02845",
      "length": 482,
      "ok": true,
      "work": 8404
    },
    {
      "certificate_hash": "sha256:c62e317d3819f3513acdb717dce89be230004518bf4ce2b0cfd43f516ffa55c3",
      "challenge_id": "sac-07783",
      "length": 482,
      "ok": true,
      "work": 8226
    },
    {
      "certificate_hash": "sha256:a09473fb0553a91a8af816c3209b373c45b65e833f1a6ca80e26cdbfa35dc25d",
      "challenge_id": "sac-10026",
      "length": 482,
      "ok": true,
      "work": 8138
    },
    {
      "certificate_hash": "sha256:416f97c08850e98cbbfbcd68ac58d7768618ecf41d6f0eadef0b70725621580c",
      "challenge_id": "sac-06909",
      "length": 486,
      "ok": true,
      "work": 7483
    },
    {
      "certificate_hash": "sha256:840f2b1ce26ce92e70953c5d927950850a28c37a7f7181d5972e28b7b7d73125",
      "challenge_id": "sac-08913",
      "length": 486,
      "ok": true,
      "work": 7704
    },
    {
      "certificate_hash": "sha256:1bb899dc960a4e0872bfb7e379de0a34000f96862840c4ca5db02b366467d35c",
      "challenge_id": "sac-02199",
      "length": 488,
      "ok": true,
      "work": 7803
    },
    {
      "certificate_hash": "sha256:f086193dedf03275d89a00301636e25ed37ae91cfea3e59b62006152ff158ea8",
      "challenge_id": "sac-06276",
      "length": 488,
      "ok": true,
      "work": 7880
    },
    {
      "certificate_hash": "sha256:528ea15a346787ae4cdc41a6acb45af8a09f13be1723ceb5af66d9079b8273ad",
      "challenge_id": "sac-03992",
      "length": 492,
      "ok": true,
      "work": 8294
    },
    {
      "certificate_hash": "sha256:8155e53facdecd1e33fa7eaace6a5c880b2343da321d68749e7e391e08f3b548",
      "challenge_id": "sac-04448",
      "length": 492,
      "ok": true,
      "work": 8301
    },
    {
      "certificate_hash": "sha256:2dde10f3b49ee226aeb0ea67c4c62cb1280b8928bdb640061f7efa17ef5dc707",
      "challenge_id": "sac-01377",
      "length": 493,
      "ok": true,
      "work": 8266
    },
    {
      "certificate_hash": "sha256:f49d6e1ea3d02a50e8d13e7c8a0c43c4aa9d48f330c6c5b329dc45f2a8388fb0",
      "challenge_id": "sac-06521",
      "length": 493,
      "ok": true,
      "work": 8336
    },
    {
      "certificate_hash": "sha256:3a32edcac0994916860ea3f61bb157865b229bf4cd4157bcc9ac4535ec45f1d4",
      "challenge_id": "sac-03516",
      "length": 494,
      "ok": true,
      "work": 8366
    },
    {
      "certificate_hash": "sha256:c4a3882c869959198fc97912bf1004be6a114d728ff8fdf4006a9767bb7ff7d4",
      "challenge_id": "sac-07238",
      "length": 494,
      "ok": true,
      "work": 8508
    },
    {
      "certificate_hash": "sha256:fdaef4f28ee608703f23e0136ef8df284cd791dfbc7c79606a4a3069cd2d9358",
      "challenge_id": "sac-08008",
      "length": 494,
      "ok": true,
      "work": 8472
    },
    {
      "certificate_hash": "sha256:109b98dae77da8dc4a8e8f0f300a07782ccc12773ee39dce57e1984a362f9ac2",
      "challenge_id": "sac-05779",
      "length": 495,
      "ok": true,
      "work": 8513
    },
    {
      "certificate_hash": "sha256:34c3a34b31a11175b3261114afb3bd1dc1baf70572ab4df21052e1c5cb0fe719",
      "challenge_id": "sac-06186",
      "length": 495,
      "ok": true,
      "work": 7869
    },
    {
      "certificate_hash": "sha256:f84325cc30459948a3c7fba426c21489063d1808ef7ca7f6198018237a9f9098",
      "challenge_id": "sac-09646",
      "length": 496,
      "ok": true,
      "work": 7848
    },
    {
      "certificate_hash": "sha256:a9703ef37ca9f3c511a28383f5604dce2f84b3beef986d85f31fe4d692554ef7",
      "challenge_id": "sac-01386",
      "length": 497,
      "ok": true,
      "work": 8649
    },
    {
      "certificate_hash": "sha256:f5f204f4dd8b66a4750fc5f368127f2ad1512b9a87196eefc649c6305454fe15",
      "challenge_id": "sac-07913",
      "length": 497,
      "ok": true,
      "work": 8659
    },
    {
      "certificate_hash": "sha256:eea4877e523da945a109986a160095c7ebe1ecfc6f74182c095cf546ac122fd5",
      "challenge_id": "sac-02308",
      "length": 498,
      "ok": true,
      "work": 8585
    },
    {
      "certificate_hash": "sha256:367fccd842f4d1494a1c30e9f11a05d0296cdc11d3e4dfbd438c101f7d48ebec",
      "challenge_id": "sac-02818",
      "length": 498,
      "ok": true,
      "work": 7852
    },
    {
      "certificate_hash": "sha256:ba4acc5e84c754fba98cf10811cd241da7996f7debe70e0f763943217692509e",
      "challenge_id": "sac-09422",
      "length": 498,
      "ok": true,
      "work": 7964
    },
    {
      "certificate_hash": "sha256:82683102eeb07ccab43df12d6da02bb1fcdb19badc011a8e46837da9d04a79b9",
      "challenge_id": "sac-05458",
      "length": 500,
      "ok": true,
      "work": 7985
    },
    {
      "certificate_hash": "sha256:69a8f24a1f653749599d7101e84c0fbfdc25a5472a55ca67b46a27e1b8e26115",
      "challenge_id": "sac-09808",
      "length": 500,
      "ok": true,
      "work": 8686
    },
    {
      "certificate_hash": "sha256:2c04c5b0a3f33f8c85077ec0951a14f3f5f8b66c1da09d97aa70e726f8f7a163",
      "challenge_id": "sac-04939",
      "length": 502,
      "ok": true,
      "work": 8002
    },
    {
      "certificate_hash": "sha256:dd6cb341ed20bd9d0c86ff199b06da778d3a3fefa588a9d6c9acc2fb7fe6aacc",
      "challenge_id": "sac-00787",
      "length": 503,
      "ok": true,
      "work": 8073
    },
    {
      "certificate_hash": "sha256:0cc01603699b877e47747bf75bf18bde94a193a810bf05106d0222d10cf669c9",
      "challenge_id": "sac-08487",
      "length": 503,
      "ok": true,
      "work": 8741
    },
    {
      "certificate_hash": "sha256:352e3fab98f7bdcfe8b83f4b164080b249de04dcb23fcc5c6355938e739d8d04",
      "challenge_id": "sac-01202",
      "length": 506,
      "ok": true,
      "work": 8788
    },
    {
      "certificate_hash": "sha256:52b3da2243528a5e0cb6d813fc1c6b91db019dc1d0c273eabc10b8dc010cd06b",
      "challenge_id": "sac-05469",
      "length": 507,
      "ok": true,
      "work": 7624
    },
    {
      "certificate_hash": "sha256:d898ed9a219039d6d599ebebafefceb9cddaa9f35387dc7d5f8b7ffb2a90e96a",
      "challenge_id": "sac-02375",
      "length": 508,
      "ok": true,
      "work": 8730
    },
    {
      "certificate_hash": "sha256:d274a839c34c337677e5633196a7773ab5b06d2e5c6bb8173bab5856ffccba9f",
      "challenge_id": "sac-03753",
      "length": 509,
      "ok": true,
      "work": 8525
    },
    {
      "certificate_hash": "sha256:4d2ad843c477e31b06bfbbdc68e1607693c0bfbbd96736b43670f153b2265e9f",
      "challenge_id": "sac-04763",
      "length": 509,
      "ok": true,
      "work": 8183
    },
    {
      "certificate_hash": "sha256:1298bf1cc3ef47568214790fdabd50562633e3d645bdb9d2bdef2e95609fc0b7",
      "challenge_id": "sac-05272",
      "length": 511,
      "ok": true,
      "work": 8179
    },
    {
      "certificate_hash": "sha256:2d5dd36b4c6e1ed782a474e456e556de5e81aa3b15c12cd6a73ebf3a50cd618c",
      "challenge_id": "sac-02490",
      "length": 512,
      "ok": true,
      "work": 8699
    },
    {
      "certificate_hash": "sha256:f97fbb798a251616c7117c53f8d419aec524a22610dd2b0d33c86c4dce48a2eb",
      "challenge_id": "sac-02972",
      "length": 512,
      "ok": true,
      "work": 8598
    },
    {
      "certificate_hash": "sha256:8ac95d5d2a79f79ae664ba3253e179961354cbe34fd52b59b41a84d1e9a666d4",
      "challenge_id": "sac-06435",
      "length": 512,
      "ok": true,
      "work": 8847
    },
    {
      "certificate_hash": "sha256:affbaa9d73ef49144db3eec609bf89496d76c06e6b953a29f2e3b97d47af3075",
      "challenge_id": "sac-09044",
      "length": 519,
      "ok": true,
      "work": 8464
    },
    {
      "certificate_hash": "sha256:f896c8d0807e25b5d58b10636513753f119315114c449d6e7a4d5bd152ba0ab9",
      "challenge_id": "sac-03643",
      "length": 520,
      "ok": true,
      "work": 8792
    },
    {
      "certificate_hash": "sha256:27c840e250a801fc1386b801db8738bb9a2fae7e830c1415e639bc057a09b70a",
      "challenge_id": "sac-06742",
      "length": 521,
      "ok": true,
      "work": 9052
    },
    {
      "certificate_hash": "sha256:adea9d4720ac83eb0de626c7e28b678b7d0b87727bb1be9b9bc5afabb107869e",
      "challenge_id": "sac-04070",
      "length": 522,
      "ok": true,
      "work": 7867
    },
    {
      "certificate_hash": "sha256:5dba56fb3216f4d73ba5ff87cb5306f22984c572a96c00458584268aa6f77844",
      "challenge_id": "sac-05718",
      "length": 523,
      "ok": true,
      "work": 9125
    },
    {
      "certificate_hash": "sha256:a35e5e8fa7f42737c5dc75def8d91cc207eaf3ad0c28af06fc7d45b75a206925",
      "challenge_id": "sac-09131",
      "length": 523,
      "ok": true,
      "work": 8912
    },
    {
      "certificate_hash": "sha256:9b7c3b944895eb6c0958616ae74cdf625d9fc9643ad6c2f97ab7a78f13e14d37",
      "challenge_id": "sac-02239",
      "length": 524,
      "ok": true,
      "work": 8966
    },
    {
      "certificate_hash": "sha256:10ced50b7e97daaa026832812a86cba1ea4a75eb0dbb375b83f8a1f6ce2ddf47",
      "challenge_id": "sac-06351",
      "length": 524,
      "ok": true,
      "work": 9220
    },
    {
      "certificate_hash": "sha256:bda64c06f329d68dae31405d58565be2fc57a0d9b618abfc9ea8b87850968452",
      "challenge_id": "sac-07083",
      "length": 524,
      "ok": true,
      "work": 9224
    },
    {
      "certificate_hash": "sha256:8d75c75b77b138b3ae572387c8234434ed1bf87def1959cc5e9c2c9817ec26bf",
      "challenge_id": "sac-05093",
      "length": 525,
      "ok": true,
      "work": 8475
    },
    {
      "certificate_hash": "sha256:da85e2aec2c498d000d4f912c2aeeefe247e760af7b287769b0a07551fa2fb68",
      "challenge_id": "sac-05239",
      "length": 525,
      "ok": true,
      "work": 8569
    },
    {
      "certificate_hash": "sha256:94fe546a2641201b4fe5535c64bca99c058c5cf70ace09fb6444c887c0b92070",
      "challenge_id": "sac-06642",
      "length": 526,
      "ok": true,
      "work": 8401
    },
    {
      "certificate_hash": "sha256:64cdb06d964f3597627af802c4867ca565a47521132d21c31bb4d1f300941db8",
      "challenge_id": "sac-08716",
      "length": 526,
      "ok": true,
      "work": 9141
    },
    {
      "certificate_hash": "sha256:376954310e3eb1f725a962e777848845eb6ea41f3829c3e29c7ad859af05bc94",
      "challenge_id": "sac-06358",
      "length": 527,
      "ok": true,
      "work": 8454
    },
    {
      "certificate_hash": "sha256:45dfae686197c8376a22e9c6e772f33b2761c1ff27aee1716e6d38c088621eae",
      "challenge_id": "sac-03109",
      "length": 528,
      "ok": true,
      "work": 8283
    },
    {
      "certificate_hash": "sha256:6424fe507a08eec2c31b867f0b9109bb7dc6a3bfb06e1fdfa834bd098bfb2d01",
      "challenge_id": "sac-07379",
      "length": 529,
      "ok": true,
      "work": 9001
    },
    {
      "certificate_hash": "sha256:2ad58a7f52ce125bb56b76d8a4f448e96f6c972683ad46e58e5d4ec292dd6db5",
      "challenge_id": "sac-07530",
      "length": 529,
      "ok": true,
      "work": 9158
    },
    {
      "certificate_hash": "sha256:12799460fb6c445edad772327ad393217401128d3b7effeabaa83d9f456cc56a",
      "challenge_id": "sac-09129",
      "length": 529,
      "ok": true,
      "work": 8051
    },
    {
      "certificate_hash": "sha256:423d278b5d3c3a226ea322e9f39ef1b4b228831706d94b38fa34af0d56c6df02",
      "challenge_id": "sac-09527",
      "length": 529,
      "ok": true,
      "work": 10569
    },
    {
      "certificate_hash": "sha256:a34d8dbfaf0fc413f696b71bec29b97d290ada553cbae02cf3aded0e1f5a923a",
      "challenge_id": "sac-02050",
      "length": 531,
      "ok": true,
      "work": 8876
    },
    {
      "certificate_hash": "sha256:e416671fb03c9ac6d07aeaba51be88d82e1ef24ad1b8feee174949fe39955fda",
      "challenge_id": "sac-00486",
      "length": 532,
      "ok": true,
      "work": 9224
    },
    {
      "certificate_hash": "sha256:9987cbc8917a38dbf55a106c9c7bb74dd4b187e4158867d6eaa6049abc83c387",
      "challenge_id": "sac-02939",
      "length": 532,
      "ok": true,
      "work": 8607
    },
    {
      "certificate_hash": "sha256:e83600884a3dbb0f607d7d0aae40f0bf2f8f6934abc7efb31dcbce30fb0a5f3e",
      "challenge_id": "sac-10016",
      "length": 535,
      "ok": true,
      "work": 8423
    },
    {
      "certificate_hash": "sha256:d455cc94bb00f3136878237f2cb1446a1059de78550d2adc7c8979cbfb01791c",
      "challenge_id": "sac-06383",
      "length": 537,
      "ok": true,
      "work": 8579
    },
    {
      "certificate_hash": "sha256:32334d76370c9c816f13ab08874b736c43afef157ad606c1bb392844d7ecdfb6",
      "challenge_id": "sac-06256",
      "length": 539,
      "ok": true,
      "work": 8541
    },
    {
      "certificate_hash": "sha256:a85719b6abb66a507dd16d7a36e819076cdf45bf1ca9bd190b598ca96556df25",
      "challenge_id": "sac-01275",
      "length": 542,
      "ok": true,
      "work": 9296
    },
    {
      "certificate_hash": "sha256:ee004fd7a1acf2a00fc0a05be95eca622e955722431a74f14bd159936c8d6bf0",
      "challenge_id": "sac-05285",
      "length": 542,
      "ok": true,
      "work": 9002
    },
    {
      "certificate_hash": "sha256:cf8bbaf5ebe35599311c171466e091ffddbdc662ba224a67ad9cd1cabed9aef8",
      "challenge_id": "sac-00017",
      "length": 543,
      "ok": true,
      "work": 9366
    },
    {
      "certificate_hash": "sha256:8ab079f9221800ea70627e974c5e76c2be46915f329f8f03ad0ec41a15b903ed",
      "challenge_id": "sac-07275",
      "length": 543,
      "ok": true,
      "work": 9298
    },
    {
      "certificate_hash": "sha256:51f59612b2a8e8b5ce3eb9d09ca38ddf5d32b30c29ec5119622cdc1cd326082c",
      "challenge_id": "sac-09184",
      "length": 545,
      "ok": true,
      "work": 8730
    },
    {
      "certificate_hash": "sha256:4a9ac1064c1e87b04334b5e63888707b52718c0513c21729fde3fc2421505a50",
      "challenge_id": "sac-08133",
      "length": 546,
      "ok": true,
      "work": 9982
    },
    {
      "certificate_hash": "sha256:bfbfcd13440d4f6e98c89a160d4174a0ac93d7ebb77880c8ed6fec0c0b399f61",
      "challenge_id": "sac-02975",
      "length": 547,
      "ok": true,
      "work": 8245
    },
    {
      "certificate_hash": "sha256:4cce4450e14293e4c89ef2ad5383601d56314a41ace8cc393ed20c3b31a61e9f",
      "challenge_id": "sac-05316",
      "length": 547,
      "ok": true,
      "work": 9612
    },
    {
      "certificate_hash": "sha256:61e998827b6fffa75ef2bc63b94cfe044d2c5f2a9da1b2a8374295847fca3b2b",
      "challenge_id": "sac-09688",
      "length": 548,
      "ok": true,
      "work": 9383
    },
    {
      "certificate_hash": "sha256:00779c3109921acfdb880efd53a10b4607969acdf3f052a63c14792f018f4180",
      "challenge_id": "sac-03352",
      "length": 550,
      "ok": true,
      "work": 8923
    },
    {
      "certificate_hash": "sha256:cbee18f7372dca6827f38f28d23c60d96b16e4927c324c54e7b32a4aadcfed42",
      "challenge_id": "sac-05900",
      "length": 550,
      "ok": true,
      "work": 9538
    },
    {
      "certificate_hash": "sha256:33e731da88d2b77d8e8af2c78c10aa7cabcd93a417ac018064d3985929a6e73a",
      "challenge_id": "sac-07351",
      "length": 550,
      "ok": true,
      "work": 9767
    },
    {
      "certificate_hash": "sha256:1e79a5999e7253327334fa30a939543f06f0ef403e5ffe175b09ca7d3a4caec3",
      "challenge_id": "sac-00318",
      "length": 551,
      "ok": true,
      "work": 8402
    },
    {
      "certificate_hash": "sha256:eb914ec94c2906370b2ac8768169e543f451177a237b0dbf42e4641413d92a83",
      "challenge_id": "sac-07948",
      "length": 551,
      "ok": true,
      "work": 9339
    },
    {
      "certificate_hash": "sha256:b25a30717b967b95ff3f6dda9c2b4e187878f128cc06ba821874ab0e37158bf7",
      "challenge_id": "sac-03740",
      "length": 552,
      "ok": true,
      "work": 8943
    },
    {
      "certificate_hash": "sha256:e391a07a494dd855f830a16e9d876bb5622204eab37c3d45adf169f5551a8146",
      "challenge_id": "sac-02967",
      "length": 553,
      "ok": true,
      "work": 9518
    },
    {
      "certificate_hash": "sha256:2d3e8a4d085ffc179592a35c82223a537047b5c345dbdfe692ef9b8be9f1bb68",
      "challenge_id": "sac-03206",
      "length": 553,
      "ok": true,
      "work": 9448
    },
    {
      "certificate_hash": "sha256:ba7aca1c120ef1273e8223f04d3c7a7cb5d3cece461384a7ddb6d7b1fae99808",
      "challenge_id": "sac-04794",
      "length": 554,
      "ok": true,
      "work": 8544
    },
    {
      "certificate_hash": "sha256:54741e557b45e398651e883f51f45cc013a3e1e87147be5363cbd7c89722b160",
      "challenge_id": "sac-00611",
      "length": 556,
      "ok": true,
      "work": 9700
    },
    {
      "certificate_hash": "sha256:f648794c786dab07d37e31faea8673b0c3f22c7be1d85c16ae5c38b695638ff2",
      "challenge_id": "sac-05799",
      "length": 556,
      "ok": true,
      "work": 9586
    },
    {
      "certificate_hash": "sha256:59fd65ffc7f005ccb561ba573c1c36066c98bd79ea478ff048d9e0d72c8e3417",
      "challenge_id": "sac-05954",
      "length": 556,
      "ok": true,
      "work": 9829
    },
    {
      "certificate_hash": "sha256:d504866623671b70b1d50c40426228eb3159d43f05a226e620bddf0059058373",
      "challenge_id": "sac-02316",
      "length": 558,
      "ok": true,
      "work": 9164
    },
    {
      "certificate_hash": "sha256:deda3b7c0c00aa5c785860cc340e1db94ce47d1559a2f0acfe8ddfe19c00b63c",
      "challenge_id": "sac-07624",
      "length": 558,
      "ok": true,
      "work": 10861
    },
    {
      "certificate_hash": "sha256:05e2667d8f471ee09fc7dffc28b6e6d807dd8eb15a98e80b74115f605f0088a4",
      "challenge_id": "sac-09080",
      "length": 558,
      "ok": true,
      "work": 9465
    },
    {
      "certificate_hash": "sha256:2615f292a5978b354643bc54605762f1ccbe59419b9895a484894ded96cc05bf",
      "challenge_id": "sac-05474",
      "length": 559,
      "ok": true,
      "work": 9568
    },
    {
      "certificate_hash": "sha256:e2265943b68c74358ae1fe479faad5bd8b1f4bd3631dd6a9dddd3971b9df7b13",
      "challenge_id": "sac-07334",
      "length": 559,
      "ok": true,
      "work": 8417
    },
    {
      "certificate_hash": "sha256:5a2a832ce73adb8e12d40f780c6e3570ded0abb461a143034c2a1e07e5d08e92",
      "challenge_id": "sac-09717",
      "length": 560,
      "ok": true,
      "work": 9154
    },
    {
      "certificate_hash": "sha256:c8f2ab69bda0f7a2dfecbaab3a42ca6f30e78d450d04e2e0bc8f2fdc329710c8",
      "challenge_id": "sac-06474",
      "length": 562,
      "ok": true,
      "work": 10290
    },
    {
      "certificate_hash": "sha256:d810dc395f26eb1ed18128fb82c4bb304efe3aac54e9a20606001c2ec954d6e1",
      "challenge_id": "sac-07137",
      "length": 562,
      "ok": true,
      "work": 8722
    },
    {
      "certificate_hash": "sha256:5d7c7db56a033f2a765b374417679848db28be90e7f87bee39a8012e1eb9cd7e",
      "challenge_id": "sac-03080",
      "length": 563,
      "ok": true,
      "work": 9667
    },
    {
      "certificate_hash": "sha256:be9370b722a1c7c937576722e1bef68df466404af2bcd8889b9eb0985170c97b",
      "challenge_id": "sac-02423",
      "length": 564,
      "ok": true,
      "work": 9741
    },
    {
      "certificate_hash": "sha256:c66d038a0152853bc8c6515325ef80ae8113531cc51ffa1a489587775247d9eb",
      "challenge_id": "sac-05125",
      "length": 564,
      "ok": true,
      "work": 9168
    },
    {
      "certificate_hash": "sha256:a01aef269e7eb3bad52e936964420a1c2960100fe147329b2393fdd2c01c7ea3",
      "challenge_id": "sac-05975",
      "length": 564,
      "ok": true,
      "work": 9101
    },
    {
      "certificate_hash": "sha256:28508f8f773cf2890fff88018abb9d2cee34d7dd234b6f012b3e3cff59602232",
      "challenge_id": "sac-00376",
      "length": 565,
      "ok": true,
      "work": 9758
    },
    {
      "certificate_hash": "sha256:3069d58daee4ef93420f2bb21675f39c85ad426c2027172751c5646bd5a58393",
      "challenge_id": "sac-06810",
      "length": 566,
      "ok": true,
      "work": 8694
    },
    {
      "certificate_hash": "sha256:856d0980263a85669409f67fe254ae4743cfd4e700a63f380392635d941657ca",
      "challenge_id": "sac-09071",
      "length": 567,
      "ok": true,
      "work": 9824
    },
    {
      "certificate_hash": "sha256:51eb938e0788c8b2aba23d8f40bfdee75cfc1e9cdedda5fb0d2792bde21af12a",
      "challenge_id": "sac-02076",
      "length": 568,
      "ok": true,
      "work": 9682
    },
    {
      "certificate_hash": "sha256:cc627605c8450063369c081a8ca18c1f13c027f3afae890fee87b6b0a83880ba",
      "challenge_id": "sac-02453",
      "length": 570,
      "ok": true,
      "work": 9036
    },
    {
      "certificate_hash": "sha256:c5d3315cdb122c5651acbd48d3331f72edc6b4733a58044b01dc90b0bb126236",
      "challenge_id": "sac-08051",
      "length": 572,
      "ok": true,
      "work": 9347
    },
    {
      "certificate_hash": "sha256:b46aaa6db75697bb55051dbd9eeac44e3bc244b60bf87f7d1acf8c583d4888a4",
      "challenge_id": "sac-01815",
      "length": 573,
      "ok": true,
      "work": 9945
    },
    {
      "certificate_hash": "sha256:80f22f33a453f64a7b04db0278dff0b211598dbed83afef6822918ccef23184d",
      "challenge_id": "sac-00136",
      "length": 575,
      "ok": true,
      "work": 9983
    },
    {
      "certificate_hash": "sha256:63e8f8cba8deb1386121a8fbbb5c160a8d73c4d508707c63bab877a1f840f57e",
      "challenge_id": "sac-08956",
      "length": 575,
      "ok": true,
      "work": 9953
    },
    {
      "certificate_hash": "sha256:f6789a38c555e269b889d453f7fe88809a9ba160839719ae2e95aa89ebc6f8e5",
      "challenge_id": "sac-08594",
      "length": 576,
      "ok": true,
      "work": 9692
    },
    {
      "certificate_hash": "sha256:ee9b4aa1fd21bf63ca5402a61be4c3ff3f0a54a3a07723c47a7aedf75cd9d433",
      "challenge_id": "sac-08893",
      "length": 577,
      "ok": true,
      "work": 10894
    },
    {
      "certificate_hash": "sha256:3b8c4726e65c293cdc6ced2b8e5d99ca17d78527e4d292018ef437d126b1a0c1",
      "challenge_id": "sac-00487",
      "length": 579,
      "ok": true,
      "work": 9605
    },
    {
      "certificate_hash": "sha256:86872f6903df4ad6a0b1ad0fa2a9de8983622fb27a307b5f3118cc4ac8cf5415",
      "challenge_id": "sac-01639",
      "length": 580,
      "ok": true,
      "work": 9626
    },
    {
      "certificate_hash": "sha256:a8bd937fa5acc5e3f4f462f4db7b9680de7c7033db1aa46dcb9d092a139302e4",
      "challenge_id": "sac-03566",
      "length": 581,
      "ok": true,
      "work": 9223
    },
    {
      "certificate_hash": "sha256:0291b64cc1d25c9c9de802c5d31e8078451c452c275032fd592e7d2be7003489",
      "challenge_id": "sac-06907",
      "length": 581,
      "ok": true,
      "work": 10563
    },
    {
      "certificate_hash": "sha256:e547ff200833c16e317a8e4b2db31a2f98f0f61cf93e2c0b688a1cfb2660814d",
      "challenge_id": "sac-08513",
      "length": 581,
      "ok": true,
      "work": 9682
    },
    {
      "certificate_hash": "sha256:ee8ccdbbe826ba2ae0283f374b726a05cb4dbaded39ca31c4f02abf6a31d2fe7",
      "challenge_id": "sac-03461",
      "length": 582,
      "ok": true,
      "work": 10069
    },
    {
      "certificate_hash": "sha256:b55b7794baf9ff1c3468dba6bae9bd1c64e342fe1c557f764d80e0c8ea289a72",
      "challenge_id": "sac-07582",
      "length": 582,
      "ok": true,
      "work": 10147
    },
    {
      "certificate_hash": "sha256:69c9a26dc98bec2098179b21dea81c573eff73683c551c6b884527e987efb0ec",
      "challenge_id": "sac-05641",
      "length": 583,
      "ok": true,
      "work": 8971
    },
    {
      "certificate_hash": "sha256:2f71f5e7a48704910fd3d9eaf19b314327b438e3683921a2ae519c19df69f9e0",
      "challenge_id": "sac-02795",
      "length": 585,
      "ok": true,
      "work": 9541
    },
    {
      "certificate_hash": "sha256:4e889c268ec513525e23b42a78a99bea8620997343fa738f3e3b52962e0adcab",
      "challenge_id": "sac-05444",
      "length": 588,
      "ok": true,
      "work": 10202
    },
    {
      "certificate_hash": "sha256:606baf6ecc18bbc9ac2b1ee788cc69b81b25e504ddb83672fc96020af27100a3",
      "challenge_id": "sac-05078",
      "length": 589,
      "ok": true,
      "work": 11870
    },
    {
      "certificate_hash": "sha256:b65b2f4ea29f94aa374e99770f9a29c6812bbb8b8f2644c4efa259ebb5a37f3c",
      "challenge_id": "sac-07992",
      "length": 590,
      "ok": true,
      "work": 9567
    },
    {
      "certificate_hash": "sha256:98ab03f0e7580732bc92ba7c7f72df8decd4c0c433fadee62501665955034e76",
      "challenge_id": "sac-08000",
      "length": 590,
      "ok": true,
      "work": 10102
    },
    {
      "certificate_hash": "sha256:eff16cb6e2ade5696d90df1ee9fc08d9a6364c3673a87bf4dfe9fc8d186f82b7",
      "challenge_id": "sac-08143",
      "length": 590,
      "ok": true,
      "work": 10148
    },
    {
      "certificate_hash": "sha256:86e8f65d1465c28dd4189f7978a347cffc581c265b0e76e612b085e0331a3e79",
      "challenge_id": "sac-01196",
      "length": 592,
      "ok": true,
      "work": 10158
    },
    {
      "certificate_hash": "sha256:1e1f088938bc861c6fb8c12c943062d86f4dcfaf9a2c966051d956146f73bcde",
      "challenge_id": "sac-05835",
      "length": 592,
      "ok": true,
      "work": 9975
    },
    {
      "certificate_hash": "sha256:b48df8c6facba6e0acda7f9f505f69fab19b0d495ca5e304e2cc08fc8f597b25",
      "challenge_id": "sac-04238",
      "length": 593,
      "ok": true,
      "work": 10281
    },
    {
      "certificate_hash": "sha256:2a6a9c6039c4208af10e77321a4775f5a400405eff30f18f946efa0fc2bd7c7e",
      "challenge_id": "sac-06867",
      "length": 593,
      "ok": true,
      "work": 9893
    },
    {
      "certificate_hash": "sha256:b4e9f341baa97f39b12c7209771641b8a81441b48896e5545561707e07527216",
      "challenge_id": "sac-08355",
      "length": 593,
      "ok": true,
      "work": 10135
    },
    {
      "certificate_hash": "sha256:a97f199c40a7208f46e51bdd4478e34c395743daacd49b3904514b90e2759ab1",
      "challenge_id": "sac-01747",
      "length": 594,
      "ok": true,
      "work": 10252
    },
    {
      "certificate_hash": "sha256:cdec842337d8c148eea6f76e3134c4f2734d80a59ab0f90605f4a6a366a2774e",
      "challenge_id": "sac-04333",
      "length": 597,
      "ok": true,
      "work": 10506
    },
    {
      "certificate_hash": "sha256:e95c2735200a9939b6bb9e33b5936107240021dcff229b7c4cec0a2cb5fab514",
      "challenge_id": "sac-01028",
      "length": 598,
      "ok": true,
      "work": 10007
    },
    {
      "certificate_hash": "sha256:a712843aee01d4c4184b80abdfb0944ce12ffdebade0c4eb9cf6f241cdcd85de",
      "challenge_id": "sac-01029",
      "length": 598,
      "ok": true,
      "work": 10409
    },
    {
      "certificate_hash": "sha256:afee9dc6a002d22335b56cd6195f226469186b07684ada720e06d5138930fce1",
      "challenge_id": "sac-03142",
      "length": 598,
      "ok": true,
      "work": 9739
    },
    {
      "certificate_hash": "sha256:b3279a28eaf798877d8babd02153aa87c78be1b45b72c245e59ef6a6dc5f8862",
      "challenge_id": "sac-03437",
      "length": 598,
      "ok": true,
      "work": 10566
    },
    {
      "certificate_hash": "sha256:7fcfd55bd91cd5d0393bd620d4c8d1fabcbfdf88b9a65909938faab2e082baf1",
      "challenge_id": "sac-09211",
      "length": 599,
      "ok": true,
      "work": 10114
    },
    {
      "certificate_hash": "sha256:7e99361d5d1b0315e0ba78c9442974ae5da91018a22e543c04b8ffb5795aa5ac",
      "challenge_id": "sac-04767",
      "length": 600,
      "ok": true,
      "work": 9551
    },
    {
      "certificate_hash": "sha256:9ef9f5341ff58d073733429e17bba43287cabd72dab4509d450d2f2a82aac24b",
      "challenge_id": "sac-09869",
      "length": 600,
      "ok": true,
      "work": 11231
    },
    {
      "certificate_hash": "sha256:0c378d7b6e4d8ffa00899f1a71336358d0e96841403540a146b42e79816ff4c3",
      "challenge_id": "sac-06426",
      "length": 601,
      "ok": true,
      "work": 10651
    },
    {
      "certificate_hash": "sha256:21c26a27e6ff55031a9a999b4904bf4be3dcc9ec3d2370a84ac5835bb6308caf",
      "challenge_id": "sac-08400",
      "length": 601,
      "ok": true,
      "work": 10625
    },
    {
      "certificate_hash": "sha256:52af83e96fce9b2420a66ad4fc3eb7c4fd47d20022ec94a348ba36fde4a7748f",
      "challenge_id": "sac-00362",
      "length": 602,
      "ok": true,
      "work": 10665
    },
    {
      "certificate_hash": "sha256:7a99e75a774f0163210ad09858692eb75f36ef5aaf77202a7c429c8a9559f42f",
      "challenge_id": "sac-09669",
      "length": 602,
      "ok": true,
      "work": 9848
    },
    {
      "certificate_hash": "sha256:0426f9467f1d389a87f3ba3a4decc4c98391a1835a0636a91b8505f2e52d3d93",
      "challenge_id": "sac-05021",
      "length": 603,
      "ok": true,
      "work": 10463
    },
    {
      "certificate_hash": "sha256:9827886f6c0b53fbddb26e67ce36a222ec7ee75b473e02f57665f5a997d2f7c7",
      "challenge_id": "sac-04497",
      "length": 605,
      "ok": true,
      "work": 9912
    },
    {
      "certificate_hash": "sha256:f7c9c2ca9118ec34933d4997928cb0a99fb26bd26f119cfad851fe28510bfaa8",
      "challenge_id": "sac-07510",
      "length": 611,
      "ok": true,
      "work": 10748
    },
    {
      "certificate_hash": "sha256:0bfc0eee76f0688420aa36127090f6786f138f1a982cf57bd8bf1c9c194668ad",
      "challenge_id": "sac-09475",
      "length": 612,
      "ok": true,
      "work": 10827
    },
    {
      "certificate_hash": "sha256:dad5cf6e54585f9cdc84cfb8c1f0884a98d15fbee761f7df5f98e63e189922f6",
      "challenge_id": "sac-06689",
      "length": 613,
      "ok": true,
      "work": 10592
    },
    {
      "certificate_hash": "sha256:233c7f15cffe2a48a1660db1f4a4c8c315c3df5970c494638b01f65b6d04f19c",
      "challenge_id": "sac-07645",
      "length": 613,
      "ok": true,
      "work": 10802
    },
    {
      "certificate_hash": "sha256:c36609951812bc5fc4421b70ee1c227113df409c75e78b21f245c785ebf9990c",
      "challenge_id": "sac-07867",
      "length": 614,
      "ok": true,
      "work": 10602
    },
    {
      "certificate_hash": "sha256:bbd74408a94a45d4354171067de9bd8a5e7cbbfef7a9c4e6faee070ea410b594",
      "challenge_id": "sac-09436",
      "length": 614,
      "ok": true,
      "work": 9985
    },
    {
      "certificate_hash": "sha256:0590dcb7460655b07f04db25a4474fe8f82971a28a8c8c4697e15e7bb71acc55",
      "challenge_id": "sac-00536",
      "length": 615,
      "ok": true,
      "work": 10846
    },
    {
      "certificate_hash": "sha256:44285a2482815e4d0fa7968f02a1ff414d83ccb6840912e1c1ffcc4f2d463bb7",
      "challenge_id": "sac-03635",
      "length": 616,
      "ok": true,
      "work": 10789
    },
    {
      "certificate_hash": "sha256:9ec6cb15901082a6010251099e3886d611e3de06434bc518d77b04a83af1ac2a",
      "challenge_id": "sac-03941",
      "length": 618,
      "ok": true,
      "work": 10620
    },
    {
      "certificate_hash": "sha256:c54946d3382a75645ae464dcd3dc9115fe64c510cfecfd7af43f8aa11f4c00dc",
      "challenge_id": "sac-04634",
      "length": 618,
      "ok": true,
      "work": 9717
    },
    {
      "certificate_hash": "sha256:bf2794d4866717fb77d822a4db3f59d5d6b267647d64ba737dd5a1f6e3a2bdcf",
      "challenge_id": "sac-05311",
      "length": 619,
      "ok": true,
      "work": 10803
    },
    {
      "certificate_hash": "sha256:59addb065ff395895a7a7392823edbb30ea51f6602901e1f45b7cd7c0f44202e",
      "challenge_id": "sac-01461",
      "length": 621,
      "ok": true,
      "work": 11690
    },
    {
      "certificate_hash": "sha256:df66f008ab58014a326a8c6b3ba8740bae17f51b6e0a31e8c5b651b3cffa747c",
      "challenge_id": "sac-02699",
      "length": 621,
      "ok": true,
      "work": 10701
    },
    {
      "certificate_hash": "sha256:1f6f1ade9a79f4a26b123fd6a8bce1ebeae67182022e77aca419fc2999e6383b",
      "challenge_id": "sac-04073",
      "length": 621,
      "ok": true,
      "work": 11067
    },
    {
      "certificate_hash": "sha256:f53a919c7cd8a8533e3d240035db55b0df4a2addc1c7bc900ba66c1ceaa73c2d",
      "challenge_id": "sac-02023",
      "length": 624,
      "ok": true,
      "work": 10864
    },
    {
      "certificate_hash": "sha256:b895f739317acc4430c134fce17469e3b3e6f25d6413389e0919e6107d1b28e0",
      "challenge_id": "sac-04483",
      "length": 624,
      "ok": true,
      "work": 10831
    },
    {
      "certificate_hash": "sha256:d90babac13f7b8ecb1623db6eb879d9407bbda87203d165ce60e71964d8a29af",
      "challenge_id": "sac-09823",
      "length": 626,
      "ok": true,
      "work": 10876
    },
    {
      "certificate_hash": "sha256:bff05d38107ab2fcfa925400a9cdc60359b7e3216f1a4a2677811fc005af29fd",
      "challenge_id": "sac-01012",
      "length": 628,
      "ok": true,
      "work": 10910
    },
    {
      "certificate_hash": "sha256:366c7cd80cf4bc596eb59e2ea41007ac639ee7d9ef16057ac9d7f0ccda51209d",
      "challenge_id": "sac-01133",
      "length": 629,
      "ok": true,
      "work": 10194
    },
    {
      "certificate_hash": "sha256:202558a4080419b3b9651877a8e78b2ecb08ca0c94dee49f617fb00e0efa9d14",
      "challenge_id": "sac-08493",
      "length": 629,
      "ok": true,
      "work": 10255
    },
    {
      "certificate_hash": "sha256:0bb592609f7e34b2c5a990fee327d9a7c28f30c5fe0be84297cee12667c0e3b1",
      "challenge_id": "sac-09165",
      "length": 631,
      "ok": true,
      "work": 11024
    },
    {
      "certificate_hash": "sha256:c4bad0ca2ba79ee3511705166be87097a577429769e3fdd587c9d91a092ba2ea",
      "challenge_id": "sac-02701",
      "length": 632,
      "ok": true,
      "work": 9899
    },
    {
      "certificate_hash": "sha256:7bb27fd38e61e100b091fb47ac5edfbc4e35c6bbc00b8c12bb8a7c1e6e06cce7",
      "challenge_id": "sac-00780",
      "length": 633,
      "ok": true,
      "work": 10989
    },
    {
      "certificate_hash": "sha256:6331db251594fa159033c1513ce621fe4a39ac26acfadf699cd9b3f1f47bbcd0",
      "challenge_id": "sac-05805",
      "length": 636,
      "ok": true,
      "work": 11158
    },
    {
      "certificate_hash": "sha256:762c07c4751dc05215013e69748db818ef233adadbf96bbe355d7f06c88f59a0",
      "challenge_id": "sac-08080",
      "length": 637,
      "ok": true,
      "work": 11851
    },
    {
      "certificate_hash": "sha256:76e8df24b4b254e00fcd2ee7b0d9ae276d794cc38e16e461500fe1fb23febded",
      "challenge_id": "sac-07043",
      "length": 638,
      "ok": true,
      "work": 11625
    },
    {
      "certificate_hash": "sha256:d8515a6111636050abde8f4920691682603ef2d015a62386c94915a986c1e4de",
      "challenge_id": "sac-01085",
      "length": 639,
      "ok": true,
      "work": 10860
    },
    {
      "certificate_hash": "sha256:e742f997fd87388ce61c7c109d78094726b143ff0ba5ba95bf9d3513ffa75b27",
      "challenge_id": "sac-05693",
      "length": 640,
      "ok": true,
      "work": 11443
    },
    {
      "certificate_hash": "sha256:31cf775b625522fc64fe4932d215e842bc572606031cbe687c9763b50aa3b193",
      "challenge_id": "sac-03305",
      "length": 641,
      "ok": true,
      "work": 13245
    },
    {
      "certificate_hash": "sha256:8129919dc8ad009d761f2a307662dc1430bc0b841e2aee2f0af7d65ee7d1ae76",
      "challenge_id": "sac-00950",
      "length": 642,
      "ok": true,
      "work": 10605
    },
    {
      "certificate_hash": "sha256:7cdecbc8cd8d2150061c549a32afb8cc4f42cbaa5708a18391fe01f330b53f03",
      "challenge_id": "sac-05160",
      "length": 642,
      "ok": true,
      "work": 10526
    },
    {
      "certificate_hash": "sha256:b3e2166cc7818aed3470fe3b68eb0ff336018cbd49c39a3b3f2a543d510e8c33",
      "challenge_id": "sac-09150",
      "length": 643,
      "ok": true,
      "work": 11179
    },
    {
      "certificate_hash": "sha256:164106b1b7f34d4cfa51d5827ea71aaf084832297d3f02c7a790dd6662ae2850",
      "challenge_id": "sac-09531",
      "length": 643,
      "ok": true,
      "work": 10375
    },
    {
      "certificate_hash": "sha256:e0050dbdefb30c53df82796c52de42949867c253167192bbf19cbb37915468b8",
      "challenge_id": "sac-00385",
      "length": 645,
      "ok": true,
      "work": 9554
    },
    {
      "certificate_hash": "sha256:a5cee6637e3c63716f15dd6e49d0503cf38c1af9d809626aaa8dca9711464ade",
      "challenge_id": "sac-03617",
      "length": 646,
      "ok": true,
      "work": 10386
    },
    {
      "certificate_hash": "sha256:512f724442bac538493e0627f42692b4a7fac287443e2c9323894b97f4c41b32",
      "challenge_id": "sac-04581",
      "length": 646,
      "ok": true,
      "work": 10802
    },
    {
      "certificate_hash": "sha256:7778d62e1b4920db916b15df5e4771f132d30ffd928804a33590311a5c979754",
      "challenge_id": "sac-03041",
      "length": 647,
      "ok": true,
      "work": 11657
    },
    {
      "certificate_hash": "sha256:fb6e8fc77695406768f27a655f833a8476738e2392dfc41645b8143f6c1d7168",
      "challenge_id": "sac-03917",
      "length": 647,
      "ok": true,
      "work": 11382
    },
    {
      "certificate_hash": "sha256:9b6f1fb0144fa6eef4b7b336875311ac73af1be74dfc5fe0129a519148ec5885",
      "challenge_id": "sac-09240",
      "length": 647,
      "ok": true,
      "work": 10457
    },
    {
      "certificate_hash": "sha256:243b1d6704231399ba47925712d7b527fac9c64b769bcf509db000f6db02bc34",
      "challenge_id": "sac-00217",
      "length": 649,
      "ok": true,
      "work": 10311
    },
    {
      "certificate_hash": "sha256:dff3db1ddf822bcc62f7a3bacbfff1592ed3683b9c6e559d9aa3d5eb197931e7",
      "challenge_id": "sac-00713",
      "length": 649,
      "ok": true,
      "work": 10883
    },
    {
      "certificate_hash": "sha256:892d755bbfae19872e7ff9d798252523707d5ce88d81359a7e946ca08e30df10",
      "challenge_id": "sac-03378",
      "length": 649,
      "ok": true,
      "work": 12935
    },
    {
      "certificate_hash": "sha256:88e707ddfdfb32b0e4b2af88b272623bad8570aad760b6cec7875968cea6133c",
      "challenge_id": "sac-00626",
      "length": 651,
      "ok": true,
      "work": 11016
    },
    {
      "certificate_hash": "sha256:0e0e581217ade2455f2d0e48a388383d639f6d7a232d4ec3bad838be03047751",
      "challenge_id": "sac-06579",
      "length": 653,
      "ok": true,
      "work": 11376
    },
    {
      "certificate_hash": "sha256:868525dcae5aa14d60e2540258d664f9784ab0eb1ecda07e46d36024b44985f7",
      "challenge_id": "sac-06588",
      "length": 654,
      "ok": true,
      "work": 10609
    },
    {
      "certificate_hash": "sha256:fc3115978850cfdc813f975e543e6e06a554ca3fc243d858de0b44c5c62903f4",
      "challenge_id": "sac-02517",
      "length": 657,
      "ok": true,
      "work": 11026
    },
    {
      "certificate_hash": "sha256:6e077d9700a1e476b178faca4e2ef4b5ebf6206c8b856dbc41003f6f091ca3e9",
      "challenge_id": "sac-00557",
      "length": 660,
      "ok": true,
      "work": 10711
    },
    {
      "certificate_hash": "sha256:24c9d8d4da64901bae122614dc0c4bb6160e72b237cc1e12e1c3ad8718faa215",
      "challenge_id": "sac-02501",
      "length": 660,
      "ok": true,
      "work": 10866
    },
    {
      "certificate_hash": "sha256:7b322fabcccfbacab1dc5c54bc8e122f257650e7f9f94bc9a5cd8bec41267461",
      "challenge_id": "sac-04905",
      "length": 660,
      "ok": true,
      "work": 11558
    },
    {
      "certificate_hash": "sha256:5048ac0ec044aeeb2c5d10e66fb5fc390f23447e34c9ac0a4c4204e16ab9ad66",
      "challenge_id": "sac-00057",
      "length": 662,
      "ok": true,
      "work": 11228
    },
    {
      "certificate_hash": "sha256:2662b9d25ac6ea3203ed0811eeab8da91dd91228504a5d96477c35e8a760629e",
      "challenge_id": "sac-08127",
      "length": 662,
      "ok": true,
      "work": 11533
    },
    {
      "certificate_hash": "sha256:46b8173f9b7d06b5f2e16487fad0561dfc8d7442c3fdd86884880cf06cd57a9e",
      "challenge_id": "sac-09385",
      "length": 662,
      "ok": true,
      "work": 11871
    },
    {
      "certificate_hash": "sha256:cccdae9ac7108594dc27cb16cf0c57265b2f046126764d6f7ca199aa5bf3e57d",
      "challenge_id": "sac-03370",
      "length": 663,
      "ok": true,
      "work": 11609
    },
    {
      "certificate_hash": "sha256:735f52b0fe4089d66de6a377e114361faea201a3827aebd3dbd266c77107bb91",
      "challenge_id": "sac-03702",
      "length": 664,
      "ok": true,
      "work": 13067
    },
    {
      "certificate_hash": "sha256:28c03ca35150e1f60ae7455483b2cedf2bbb31cd574e8c976e8563c8e4b32c64",
      "challenge_id": "sac-02156",
      "length": 665,
      "ok": true,
      "work": 11844
    },
    {
      "certificate_hash": "sha256:2bb5b9758232e8cca7272011894633e0a17ccebbaf4a478489c45eaa87b7bd6c",
      "challenge_id": "sac-07373",
      "length": 667,
      "ok": true,
      "work": 10814
    },
    {
      "certificate_hash": "sha256:f17ec0392e128cbabffadf46717532d630307184d31cd953c4e122945dc5dd67",
      "challenge_id": "sac-08081",
      "length": 667,
      "ok": true,
      "work": 10871
    },
    {
      "certificate_hash": "sha256:30fd79f2bd6dafe5c5ba26df935f86c6c52feae170409ecfabb0d236c1cd2c88",
      "challenge_id": "sac-02628",
      "length": 669,
      "ok": true,
      "work": 11280
    },
    {
      "certificate_hash": "sha256:7b7d4a0207db1f697f7f1a9e1e5985d9e8604d04951429c69b546b7b5df31dab",
      "challenge_id": "sac-05529",
      "length": 669,
      "ok": true,
      "work": 11712
    },
    {
      "certificate_hash": "sha256:ef200fd06fcdee16ccf6430da6d8225164b6d0513f7aaaa8a09d4838e17be000",
      "challenge_id": "sac-04881",
      "length": 670,
      "ok": true,
      "work": 11468
    },
    {
      "certificate_hash": "sha256:41d156e962a49e12b4f6394e3a3d50a49d6ab128acc598443b45a42558f9ecf7",
      "challenge_id": "sac-05162",
      "length": 671,
      "ok": true,
      "work": 10966
    },
    {
      "certificate_hash": "sha256:a6b2f1c541ad53432544bc6f575f1096d87df78e3abe45406e80ed8dc81aadc4",
      "challenge_id": "sac-07972",
      "length": 671,
      "ok": true,
      "work": 11664
    },
    {
      "certificate_hash": "sha256:1136965a4df2965ac052dd515f4ea0978edf43f17b70de4433d63005a434412e",
      "challenge_id": "sac-09469",
      "length": 672,
      "ok": true,
      "work": 16122
    },
    {
      "certificate_hash": "sha256:1e939fde529fc7f9497d7edd75978487ed9a9a69231a740c1b15c3e224a81b05",
      "challenge_id": "sac-08824",
      "length": 673,
      "ok": true,
      "work": 11955
    },
    {
      "certificate_hash": "sha256:502a60a9202f5deb26bf0fc8149c076d705eae5042e81319d2eb8f7301de2ca6",
      "challenge_id": "sac-03243",
      "length": 674,
      "ok": true,
      "work": 11229
    },
    {
      "certificate_hash": "sha256:b2ada545c26fe0525fe445ef9fb1136a2b6f51c19094a48160e18f040c56b040",
      "challenge_id": "sac-02957",
      "length": 675,
      "ok": true,
      "work": 10761
    },
    {
      "certificate_hash": "sha256:0c5bb0e8c1e8a9ad1c08c2955f36e2a729e8c3e6fa119862245e79e5f54af131",
      "challenge_id": "sac-00252",
      "length": 678,
      "ok": true,
      "work": 10411
    },
    {
      "certificate_hash": "sha256:5a0c261d612e034f6358834b65312585ceca929ab8ba12a27c0e2d3f86eec782",
      "challenge_id": "sac-01099",
      "length": 678,
      "ok": true,
      "work": 11104
    },
    {
      "certificate_hash": "sha256:4dafc55a8ea5855d30c8fa37ee59817ce0d13102350fa748fda8a2f3d95f2b25",
      "challenge_id": "sac-08244",
      "length": 679,
      "ok": true,
      "work": 11413
    },
    {
      "certificate_hash": "sha256:b72025371e4c376cb671b6239d7923485873f3a0ebb078ec40854d858e5d36a3",
      "challenge_id": "sac-02064",
      "length": 681,
      "ok": true,
      "work": 11882
    },
    {
      "certificate_hash": "sha256:58a5b32cb6aff6edd46cca672fc3bbb9b00689e9ff0fd384a5909fcd95d3cc38",
      "challenge_id": "sac-03939",
      "length": 682,
      "ok": true,
      "work": 12258
    },
    {
      "certificate_hash": "sha256:2aa0f36bf0807ce94370121ce8cb0244ba01a7af14d9f4e6bcf007a42b15acba",
      "challenge_id": "sac-08858",
      "length": 685,
      "ok": true,
      "work": 12322
    },
    {
      "certificate_hash": "sha256:99f134f00151ad21dde09766bb3fbca850be5017790dcc4ab8770b7552fb58e2",
      "challenge_id": "sac-00092",
      "length": 687,
      "ok": true,
      "work": 11899
    },
    {
      "certificate_hash": "sha256:9b7888a3f3a2325372a2eae6701c22ddb334f2ae8fe90d5f606644400b479334",
      "challenge_id": "sac-00384",
      "length": 687,
      "ok": true,
      "work": 13612
    },
    {
      "certificate_hash": "sha256:c610992d406d713c94d69793be4a9f701667aa350eacdcf5826d3a9349d08088",
      "challenge_id": "sac-01943",
      "length": 687,
      "ok": true,
      "work": 11223
    },
    {
      "certificate_hash": "sha256:81038918a7d99cf4e8fd85acb18f1e0949de3f558352e104175f57057eeb5e9f",
      "challenge_id": "sac-03490",
      "length": 688,
      "ok": true,
      "work": 12098
    },
    {
      "certificate_hash": "sha256:83a5cf5e73be57b4a18925eebe48e10e17bf5effe87936101864cfe31d013d9b",
      "challenge_id": "sac-09331",
      "length": 689,
      "ok": true,
      "work": 12155
    },
    {
      "certificate_hash": "sha256:330dd204fc6424ddf1a8754fbef9ae8c469942f83e393ee781d5a2d8075f9621",
      "challenge_id": "sac-00478",
      "length": 693,
      "ok": true,
      "work": 11639
    },
    {
      "certificate_hash": "sha256:5a9f4d2d18a244eee4e05b302e1f561476e5f935c7d105647f7b56b58f915d4b",
      "challenge_id": "sac-02920",
      "length": 693,
      "ok": true,
      "work": 12834
    },
    {
      "certificate_hash": "sha256:7a1ef9fac2b552032060b3668f318c234a087ef33e3e700de6a73a6bfbe19efa",
      "challenge_id": "sac-04871",
      "length": 693,
      "ok": true,
      "work": 12038
    },
    {
      "certificate_hash": "sha256:d92333a9f031a2619d73b2715a7d0339fa06adf58523304b2b98cdc4b12c2e9c",
      "challenge_id": "sac-03087",
      "length": 694,
      "ok": true,
      "work": 14485
    },
    {
      "certificate_hash": "sha256:bb86de5e2ec1c53446e048cd671a210fed7c2ca85d5442f375842e4fc18ce92b",
      "challenge_id": "sac-00736",
      "length": 695,
      "ok": true,
      "work": 11895
    },
    {
      "certificate_hash": "sha256:29d69cf630c4cbc281ff0218f417420766f1f3a30d603fb7b7ea8331b35cc049",
      "challenge_id": "sac-07337",
      "length": 697,
      "ok": true,
      "work": 14200
    },
    {
      "certificate_hash": "sha256:47c062f9e4bbaca99d309ba7478e65aee288200e6fe5c91111ef0563bfa0edc3",
      "challenge_id": "sac-08877",
      "length": 697,
      "ok": true,
      "work": 11674
    },
    {
      "certificate_hash": "sha256:b36f727257b9c21330ef1bc4a0ad3cfd415910b81e4fa62ef51438d84af9d0b5",
      "challenge_id": "sac-07007",
      "length": 699,
      "ok": true,
      "work": 11028
    },
    {
      "certificate_hash": "sha256:babdc5c88bc04991b0865f4529dad0638310f5b9fdecd7dacdad9f52ff971806",
      "challenge_id": "sac-03082",
      "length": 700,
      "ok": true,
      "work": 11406
    },
    {
      "certificate_hash": "sha256:a4cacaf4efac6b3495847f7ed2a479b13e4769aced0bff9f60af1be1f7c068f0",
      "challenge_id": "sac-03217",
      "length": 701,
      "ok": true,
      "work": 11208
    },
    {
      "certificate_hash": "sha256:94d4e7348ca178f5a1d30cf45f822d4a151d1d673997325c195a6d391f7de27b",
      "challenge_id": "sac-08520",
      "length": 701,
      "ok": true,
      "work": 12630
    },
    {
      "certificate_hash": "sha256:972fad40272e88910fe77a73d398286b9a04dacacd30c1df5d3a8e4f16067397",
      "challenge_id": "sac-09280",
      "length": 703,
      "ok": true,
      "work": 10847
    },
    {
      "certificate_hash": "sha256:4db7f67c910bc0c9fee818c260921a4d879dde5226f1d1b42cdf469ef5f1840b",
      "challenge_id": "sac-05554",
      "length": 705,
      "ok": true,
      "work": 12352
    },
    {
      "certificate_hash": "sha256:845d15ebd8df1724e542b86e293dd4c37ce56640535d8274cb6d68e82f4c1b4b",
      "challenge_id": "sac-03450",
      "length": 707,
      "ok": true,
      "work": 12506
    },
    {
      "certificate_hash": "sha256:b5287b5e93621954a68da38f12f8399f0edaccfc44371410fe2bedf0042e02ba",
      "challenge_id": "sac-06359",
      "length": 709,
      "ok": true,
      "work": 12502
    },
    {
      "certificate_hash": "sha256:457acddef70f116cb790b9ddda05ac71bf53f981b6d235520f5efd2de4983f78",
      "challenge_id": "sac-09298",
      "length": 712,
      "ok": true,
      "work": 13173
    },
    {
      "certificate_hash": "sha256:69e3a797660e4aa8dc1e08d4c583645b5d8ea94a4f32f93e62269502418175f4",
      "challenge_id": "sac-09036",
      "length": 713,
      "ok": true,
      "work": 13693
    },
    {
      "certificate_hash": "sha256:2e789809b52a3a085410406c43877849462a243386b306cf05d830b0b4b4f72e",
      "challenge_id": "sac-07416",
      "length": 714,
      "ok": true,
      "work": 11573
    },
    {
      "certificate_hash": "sha256:b113a7b9b61fa9eefbcffbae0a4d27d75551bac0126a3486011e6abf6f96f80b",
      "challenge_id": "sac-00560",
      "length": 715,
      "ok": true,
      "work": 11449
    },
    {
      "certificate_hash": "sha256:85ec47ffd1c0666e30dc950f44ba297e60ab4d3a93b4a2763352fe5db4c5672f",
      "challenge_id": "sac-02128",
      "length": 721,
      "ok": true,
      "work": 12165
    },
    {
      "certificate_hash": "sha256:12545c672cc6f5ed2bcbb4e6dd2e69ae2584c5eb8a368d2ffd10a785eebda565",
      "challenge_id": "sac-06461",
      "length": 722,
      "ok": true,
      "work": 14520
    },
    {
      "certificate_hash": "sha256:97085b23edc2f507a7c2cebd5821666b4c561e970fd993b71da489c96b65a4c8",
      "challenge_id": "sac-07662",
      "length": 722,
      "ok": true,
      "work": 12894
    }
  ]
}
```

## `submission/stable/part-03.txt`

Solution lines: 354. Bytes: 873968. sha256: `4d473ebd017e1ffb817d4e92463151d48ebca6cb104f429bd289115cea2cfef5`. Exit code: 0.

```json
{
  "accepted": true,
  "results": [
    {
      "certificate_hash": "sha256:d82788a119d0037fa2f336b0352947bf6ac21f8f540651bb7a5916df85b8aa87",
      "challenge_id": "sac-05556",
      "length": 724,
      "ok": true,
      "work": 12660
    },
    {
      "certificate_hash": "sha256:e4555738d78fcdf4f87e1024e7a79df5782b661366f2e08d3fbce50c41858e44",
      "challenge_id": "sac-06536",
      "length": 726,
      "ok": true,
      "work": 11927
    },
    {
      "certificate_hash": "sha256:4aa97ae95057a1beb4ef32a08d9d0d0fcda8ef67884dda5917c6c42a43488440",
      "challenge_id": "sac-02214",
      "length": 728,
      "ok": true,
      "work": 11774
    },
    {
      "certificate_hash": "sha256:8ca9a6dccc05815b94a8fa37b0df8d6a2ed69668a4ef208b23c177d47a13b4b7",
      "challenge_id": "sac-09035",
      "length": 730,
      "ok": true,
      "work": 12589
    },
    {
      "certificate_hash": "sha256:76368ae2e179f58309265e1ff2c26a0c34f5d8b3b23f8c15906e69cfeff9ac0b",
      "challenge_id": "sac-07203",
      "length": 731,
      "ok": true,
      "work": 13092
    },
    {
      "certificate_hash": "sha256:e070d1c836bb8ea0afaf5f74c85a5f01f77ad2738ea04c411905915d8aba316a",
      "challenge_id": "sac-01084",
      "length": 733,
      "ok": true,
      "work": 11776
    },
    {
      "certificate_hash": "sha256:768d6c3a0b08583fd148877bd6a10aaf62754563600e0d7b4cab10c77efde8bf",
      "challenge_id": "sac-09277",
      "length": 734,
      "ok": true,
      "work": 12597
    },
    {
      "certificate_hash": "sha256:7b7f09265f305a84dd577ced1a58d8772d66eb3606228a017020d8b7d1e8bf92",
      "challenge_id": "sac-09269",
      "length": 736,
      "ok": true,
      "work": 12889
    },
    {
      "certificate_hash": "sha256:598ce38b284a254b2321af5cb84e7b02e74f5d7fe786fcd80d6e99bb6b63a511",
      "challenge_id": "sac-06963",
      "length": 741,
      "ok": true,
      "work": 11913
    },
    {
      "certificate_hash": "sha256:541b9f621f1b3d559e9f6f44bf2d6f90f63d58e8c7afe60c5cf191ef9b2658df",
      "challenge_id": "sac-09941",
      "length": 744,
      "ok": true,
      "work": 13173
    },
    {
      "certificate_hash": "sha256:ddfc36f7e9bac2013a8a841835b822fe44a6821e7a516bac01eabae4fa4a1946",
      "challenge_id": "sac-05340",
      "length": 750,
      "ok": true,
      "work": 13305
    },
    {
      "certificate_hash": "sha256:1aa442adbe0692d9e8c8087efad3409a9730477f9a3f10f30e293d5749823609",
      "challenge_id": "sac-06227",
      "length": 751,
      "ok": true,
      "work": 13180
    },
    {
      "certificate_hash": "sha256:8a355e094090718a745f7001b050b8f01829d1b4a7b4efdf493da588ead06d53",
      "challenge_id": "sac-01868",
      "length": 753,
      "ok": true,
      "work": 12502
    },
    {
      "certificate_hash": "sha256:3bf9e2fde08f63468bcac78a639b8ec4785044cf793daf6a066b059c765120ba",
      "challenge_id": "sac-02784",
      "length": 753,
      "ok": true,
      "work": 12749
    },
    {
      "certificate_hash": "sha256:8d417edc1022b13da6774ca002f58be5d54e02dfc6d8a6f2354d926c7a1d46b0",
      "challenge_id": "sac-05322",
      "length": 753,
      "ok": true,
      "work": 13091
    },
    {
      "certificate_hash": "sha256:6d53fb9d47f040c6a96b7a3ed906e04a0ee047eb5c3bacc7d6c1aeb55ca86bc6",
      "challenge_id": "sac-05842",
      "length": 758,
      "ok": true,
      "work": 13559
    },
    {
      "certificate_hash": "sha256:6898d93b0c2e601ce70044be336a22cae04777b4cb3c387a92993324ddf09926",
      "challenge_id": "sac-07890",
      "length": 758,
      "ok": true,
      "work": 12064
    },
    {
      "certificate_hash": "sha256:9997576aba0451b53c2dfc2bf9aac4c655c6f70d443af12c6ed1fec1b24e6453",
      "challenge_id": "sac-07917",
      "length": 758,
      "ok": true,
      "work": 13883
    },
    {
      "certificate_hash": "sha256:d707e2677e3fabd305b01a12f7103cf53293a4456817defd44969f43d762f90f",
      "challenge_id": "sac-07886",
      "length": 760,
      "ok": true,
      "work": 13183
    },
    {
      "certificate_hash": "sha256:e612fc27ae582572a005589e9dc7eae3b8fe97e66a060510d2975d20be4ea97d",
      "challenge_id": "sac-08835",
      "length": 760,
      "ok": true,
      "work": 13731
    },
    {
      "certificate_hash": "sha256:e236b95f3793576aee708ed72bac3b56ac4ff45ef01ddad6491fc7424cc35a9f",
      "challenge_id": "sac-08995",
      "length": 761,
      "ok": true,
      "work": 13572
    },
    {
      "certificate_hash": "sha256:705825400c04f798fc21d4b201c1f7cd90daf32f6dd2582ed7fb80af31486604",
      "challenge_id": "sac-02956",
      "length": 763,
      "ok": true,
      "work": 13567
    },
    {
      "certificate_hash": "sha256:7a074cb3f943b8d9d34d56e9bf017a9a498719ca11a9917fb218f02ba7286b17",
      "challenge_id": "sac-07884",
      "length": 764,
      "ok": true,
      "work": 13472
    },
    {
      "certificate_hash": "sha256:ee9ae1fb067fc6299c51e49711c76cf2bd9e9ba9ceebaa82c1b75c4fec927848",
      "challenge_id": "sac-04230",
      "length": 765,
      "ok": true,
      "work": 14005
    },
    {
      "certificate_hash": "sha256:fb08a7bcb5abf2cb0ddca435d81781e4dd965695c3062d48f9addd7cc94fcfdf",
      "challenge_id": "sac-08792",
      "length": 769,
      "ok": true,
      "work": 13591
    },
    {
      "certificate_hash": "sha256:fdc875fe41c38ab6d1c6f668458d6426984c8259404025b2ed6928e2f2f87967",
      "challenge_id": "sac-01182",
      "length": 772,
      "ok": true,
      "work": 12647
    },
    {
      "certificate_hash": "sha256:24131a3f02c515ffd01a05f224a512677a20636c4760969ee98d1b5f47cd6145",
      "challenge_id": "sac-04496",
      "length": 774,
      "ok": true,
      "work": 13617
    },
    {
      "certificate_hash": "sha256:9677c75d16c117ec1703317c8874ce07a324132ca879b585067b017e4a35a3f7",
      "challenge_id": "sac-04839",
      "length": 776,
      "ok": true,
      "work": 12733
    },
    {
      "certificate_hash": "sha256:f0f906559500571645b1e181144d572c2182cb35f3d7e6ec7d6816c2e559e0f7",
      "challenge_id": "sac-07027",
      "length": 777,
      "ok": true,
      "work": 15386
    },
    {
      "certificate_hash": "sha256:f37e616d0dec385268906d0003ae9b99f2e9c0aa89a98e18c98f99f153e095c1",
      "challenge_id": "sac-02127",
      "length": 779,
      "ok": true,
      "work": 13384
    },
    {
      "certificate_hash": "sha256:46f2f4839f51ccf7f6994417fa2a79ae155079f5c3d7ee3e5d57d0e2e563f2c2",
      "challenge_id": "sac-01912",
      "length": 781,
      "ok": true,
      "work": 14156
    },
    {
      "certificate_hash": "sha256:50ec76f395484aef95b8985e01e4f7f116a86bd7e2746ff0a6816b5bf9ccdb1a",
      "challenge_id": "sac-03178",
      "length": 784,
      "ok": true,
      "work": 12454
    },
    {
      "certificate_hash": "sha256:8fda2a3200da95a448f941563c95748b72d1fb51e95de902b8523fc6e5d9c3b4",
      "challenge_id": "sac-04747",
      "length": 787,
      "ok": true,
      "work": 12477
    },
    {
      "certificate_hash": "sha256:71b8cbc577b20fcb2b20feea33e721c8fbe3a45ac90735d73ea5d065c4f67570",
      "challenge_id": "sac-00389",
      "length": 790,
      "ok": true,
      "work": 12911
    },
    {
      "certificate_hash": "sha256:b98950fd642a37ec588d4b10bcfd3ef421ff1c010f3fd8d33bf67e0b27ce369f",
      "challenge_id": "sac-00666",
      "length": 793,
      "ok": true,
      "work": 14092
    },
    {
      "certificate_hash": "sha256:6ef0c99b46c4fbd749271d652b033e805083c245f0058d922d62d0d0c49c7baf",
      "challenge_id": "sac-04912",
      "length": 796,
      "ok": true,
      "work": 16797
    },
    {
      "certificate_hash": "sha256:7254910c699cfebe5152fdf40dbbd570cc816195898826fbb8262195f55c1622",
      "challenge_id": "sac-00581",
      "length": 797,
      "ok": true,
      "work": 13850
    },
    {
      "certificate_hash": "sha256:dda5ec42edf58418d5da88c9e965c9eb9c71ce5b125f5a8602cb2894e98be25b",
      "challenge_id": "sac-05435",
      "length": 799,
      "ok": true,
      "work": 13409
    },
    {
      "certificate_hash": "sha256:49d5e7c31dd4d8d505b0faca40da560ef8990b25ee86eb63dbbd4228d48f54de",
      "challenge_id": "sac-00946",
      "length": 800,
      "ok": true,
      "work": 13474
    },
    {
      "certificate_hash": "sha256:f2c6d4963d04830ffcca8bad4494e076204f7f17e620d97eb856e408d83a6f0a",
      "challenge_id": "sac-05071",
      "length": 801,
      "ok": true,
      "work": 12829
    },
    {
      "certificate_hash": "sha256:19c93703dfc27f17049aba7cee1c87a251a62a9b47388c83d20745871f36c31c",
      "challenge_id": "sac-05540",
      "length": 801,
      "ok": true,
      "work": 16206
    },
    {
      "certificate_hash": "sha256:099f9095a8ec907d7b8aa3cea55c54fb04e866f3e3333e8855d650052630acc2",
      "challenge_id": "sac-06392",
      "length": 803,
      "ok": true,
      "work": 14711
    },
    {
      "certificate_hash": "sha256:0ea44144b47de47d1fabaca906d85f429c83fb25ec2c3559ff472bec755c6138",
      "challenge_id": "sac-07325",
      "length": 803,
      "ok": true,
      "work": 13677
    },
    {
      "certificate_hash": "sha256:aea94840ceec80b729a1e9019445216b725cfc95af79188180f113505fdf86e3",
      "challenge_id": "sac-03187",
      "length": 805,
      "ok": true,
      "work": 15972
    },
    {
      "certificate_hash": "sha256:87dc3d8e547efc2fa433deb341df89019d89eac141f85eaccdff6204dc159311",
      "challenge_id": "sac-06904",
      "length": 806,
      "ok": true,
      "work": 13994
    },
    {
      "certificate_hash": "sha256:c892359a2c60771ad07fdc94000eee35f6d2587e47e07314e1c93382232c7632",
      "challenge_id": "sac-04270",
      "length": 807,
      "ok": true,
      "work": 14508
    },
    {
      "certificate_hash": "sha256:2fcfa90890b463f6801c6d0003cd9da20b3cec208aa96a9c9b1cc83cf41bc29a",
      "challenge_id": "sac-09998",
      "length": 808,
      "ok": true,
      "work": 12896
    },
    {
      "certificate_hash": "sha256:4527d17488cd64e6ffa11f004c38246074c70918540d29ac48f0f738b7016b93",
      "challenge_id": "sac-05110",
      "length": 809,
      "ok": true,
      "work": 13005
    },
    {
      "certificate_hash": "sha256:8c2c658b68f68d1d1d4e1070fc91d0231bb4bdb18dd085bf962d0bebc7361b55",
      "challenge_id": "sac-00572",
      "length": 813,
      "ok": true,
      "work": 14452
    },
    {
      "certificate_hash": "sha256:65f453d43b6b60e67ad77db91718ca9e0295ad21aced7552205447a411d2e21f",
      "challenge_id": "sac-00534",
      "length": 816,
      "ok": true,
      "work": 14153
    },
    {
      "certificate_hash": "sha256:3992bd6484c91f8a1709afa2b6ce1b2ef5a3f0e197de00b9268f682637964543",
      "challenge_id": "sac-06161",
      "length": 816,
      "ok": true,
      "work": 14006
    },
    {
      "certificate_hash": "sha256:c1ea124beccc07898258f424eabc78c3f71fde7945732bbaf3d98727289ea285",
      "challenge_id": "sac-05759",
      "length": 817,
      "ok": true,
      "work": 13342
    },
    {
      "certificate_hash": "sha256:574ff37f81f12b448cc9b5c61d73937da6fd5ea1e5b6d811697dc168ea68b9d1",
      "challenge_id": "sac-09862",
      "length": 817,
      "ok": true,
      "work": 13730
    },
    {
      "certificate_hash": "sha256:90313afa9135815867bdeb185d4270f51436163e371d6b86aeaabe38dc36c26d",
      "challenge_id": "sac-08031",
      "length": 818,
      "ok": true,
      "work": 16046
    },
    {
      "certificate_hash": "sha256:96016bb9c76e420d6fcbce2d4625da5d1aa2282e5240e5533d8fb57182294bea",
      "challenge_id": "sac-00525",
      "length": 819,
      "ok": true,
      "work": 17236
    },
    {
      "certificate_hash": "sha256:b3ceb3f1bb3160f3f2aa9fec61be183dbd654cc9f55107b7dcafe16673417ff1",
      "challenge_id": "sac-06261",
      "length": 820,
      "ok": true,
      "work": 13409
    },
    {
      "certificate_hash": "sha256:99c9eefa6e443a49fdf1c0611867a8a1c573fa050ad5315573cdbf11fa54f1da",
      "challenge_id": "sac-01276",
      "length": 827,
      "ok": true,
      "work": 13110
    },
    {
      "certificate_hash": "sha256:9f2a7bc486ef67c9613532cd389e894a73461be7aa580128a3485803491a3e95",
      "challenge_id": "sac-07456",
      "length": 827,
      "ok": true,
      "work": 14618
    },
    {
      "certificate_hash": "sha256:c3fd19603f7e8e736822dc77bb83bf6e44a4010162e5960f9f4aed194d64b87b",
      "challenge_id": "sac-00023",
      "length": 828,
      "ok": true,
      "work": 13962
    },
    {
      "certificate_hash": "sha256:07eb229bab41591f6685ca8101b51d7c338c1853974ca292811de67e010be934",
      "challenge_id": "sac-06646",
      "length": 828,
      "ok": true,
      "work": 14200
    },
    {
      "certificate_hash": "sha256:d4d17da0a69fef4a263c3934e42a00ad73a28baf67f97aaedb9edf8edf12f420",
      "challenge_id": "sac-05773",
      "length": 830,
      "ok": true,
      "work": 14213
    },
    {
      "certificate_hash": "sha256:a88f9fc6ff3c100debfbbb3ae7b3206dd98ccb1a14adbbaad531c6fc503182fc",
      "challenge_id": "sac-00281",
      "length": 835,
      "ok": true,
      "work": 14975
    },
    {
      "certificate_hash": "sha256:02b79ea48db2cfcf4ad7a4378ec20f9ad2678978280ba54865fa416634cb8ce8",
      "challenge_id": "sac-01867",
      "length": 836,
      "ok": true,
      "work": 13618
    },
    {
      "certificate_hash": "sha256:f692a2a999625365c675aac60d99498429770243f8ce16c948bfd44a2a04e3be",
      "challenge_id": "sac-01193",
      "length": 837,
      "ok": true,
      "work": 14366
    },
    {
      "certificate_hash": "sha256:76d3fbacaef41735f44b895221d50a5e61e723fd1693dd4b0e19d238dc5e2929",
      "challenge_id": "sac-09874",
      "length": 838,
      "ok": true,
      "work": 13591
    },
    {
      "certificate_hash": "sha256:ec61976f83aba2da2ca084fd93e0e430208380d1aed23264dada79eb224da157",
      "challenge_id": "sac-01436",
      "length": 839,
      "ok": true,
      "work": 14748
    },
    {
      "certificate_hash": "sha256:9e45346b48d80f85c99db5234bc21e2e01c5c8b1777cdd0e7a17f9a706a72619",
      "challenge_id": "sac-03068",
      "length": 839,
      "ok": true,
      "work": 13898
    },
    {
      "certificate_hash": "sha256:03c20a9104e36d1b31a639ee6e85b6defb70d67aeca89c52b2409ad314372024",
      "challenge_id": "sac-08687",
      "length": 840,
      "ok": true,
      "work": 15144
    },
    {
      "certificate_hash": "sha256:5714967926d6788489b68fd55866c83ef01d5bfe53df6014b6984007fe9dd087",
      "challenge_id": "sac-06772",
      "length": 841,
      "ok": true,
      "work": 13636
    },
    {
      "certificate_hash": "sha256:fcb3bcf97292c740bf4547c56125a919e7c6879c92052e7b1672ba9eba586f6d",
      "challenge_id": "sac-07737",
      "length": 842,
      "ok": true,
      "work": 15175
    },
    {
      "certificate_hash": "sha256:5f3de2f8f3827f842f7b1438e87a6f0d290607fee183af55be9e52cb849c8433",
      "challenge_id": "sac-01978",
      "length": 847,
      "ok": true,
      "work": 15511
    },
    {
      "certificate_hash": "sha256:70d6b20324a318caeb7d19eb698a58dec975b043812aa5f11b1e0ad3033d10b3",
      "challenge_id": "sac-08366",
      "length": 847,
      "ok": true,
      "work": 16018
    },
    {
      "certificate_hash": "sha256:548f88aaccec1060d5e085be724fb3bedc462b13207fdc2555e967c4c0985312",
      "challenge_id": "sac-09489",
      "length": 848,
      "ok": true,
      "work": 14204
    },
    {
      "certificate_hash": "sha256:3f6289f5b55156946e05bba51bd043cb4270760781d2a73e920cdc964d49dbe1",
      "challenge_id": "sac-06391",
      "length": 850,
      "ok": true,
      "work": 14438
    },
    {
      "certificate_hash": "sha256:bcc83921f76110206cfb5f51f1da518df8c4d26740429b1dd20b45e71debd741",
      "challenge_id": "sac-00559",
      "length": 852,
      "ok": true,
      "work": 14698
    },
    {
      "certificate_hash": "sha256:049bbc577422c30101afbb4567a07e6e3c2438ad8c1f1a80147d04dffce3759d",
      "challenge_id": "sac-08496",
      "length": 853,
      "ok": true,
      "work": 14734
    },
    {
      "certificate_hash": "sha256:e685256ff386bcb0a52e2c622a0fcb34c799cabedca8ae335bd9d494e5beb1cf",
      "challenge_id": "sac-03288",
      "length": 854,
      "ok": true,
      "work": 16827
    },
    {
      "certificate_hash": "sha256:d678e433e62422fb6db1120f7608bdd2fd3118a7c10b0e6e23ca33c89f1de020",
      "challenge_id": "sac-08703",
      "length": 854,
      "ok": true,
      "work": 14178
    },
    {
      "certificate_hash": "sha256:61ea5b42ae3811ac1a42afeb57875c1c3d754b03a4ef60a533bd963ddf4cf220",
      "challenge_id": "sac-07801",
      "length": 856,
      "ok": true,
      "work": 14938
    },
    {
      "certificate_hash": "sha256:a52c268d7b401479709f59e42447e47ef455ce70eeb1c824c6b94b145e714d2b",
      "challenge_id": "sac-01011",
      "length": 857,
      "ok": true,
      "work": 14259
    },
    {
      "certificate_hash": "sha256:7509db07b5872d62808d2ce51036bc1a1633b3f0846600245e797cd96e6d987e",
      "challenge_id": "sac-09233",
      "length": 857,
      "ok": true,
      "work": 15310
    },
    {
      "certificate_hash": "sha256:9f10321cedebe5f65f2fa2013aa15768f38301535715b1ad7cdfdf30163c7119",
      "challenge_id": "sac-05889",
      "length": 861,
      "ok": true,
      "work": 14192
    },
    {
      "certificate_hash": "sha256:2cd1b7f6a727dede5fc991bd07ee4b02713d14593cfc6582059edf68c7e2535d",
      "challenge_id": "sac-07900",
      "length": 862,
      "ok": true,
      "work": 15298
    },
    {
      "certificate_hash": "sha256:ee92f26244d2119bf351c1ca650836269a11f46fff6deafa8cf89f1cd5c17bb9",
      "challenge_id": "sac-06881",
      "length": 863,
      "ok": true,
      "work": 15484
    },
    {
      "certificate_hash": "sha256:c9085a01350a7a06042d977c75f969cb7f924024ed8edb173fbe4b4236320b3b",
      "challenge_id": "sac-03402",
      "length": 865,
      "ok": true,
      "work": 14219
    },
    {
      "certificate_hash": "sha256:4b2cd9aa79de561225d93517c8f1e90f8e74d76f0d8fd7b503841b2680bb0144",
      "challenge_id": "sac-06818",
      "length": 865,
      "ok": true,
      "work": 14223
    },
    {
      "certificate_hash": "sha256:3345156b20848b00a23f2d3ada1e3e121d34254e5d199f99057fa4794e0c4d60",
      "challenge_id": "sac-05414",
      "length": 866,
      "ok": true,
      "work": 14752
    },
    {
      "certificate_hash": "sha256:06a607e77ecc3f827feded01750253c5066e2ce6992955cd64d0f737f71f4bbd",
      "challenge_id": "sac-02026",
      "length": 867,
      "ok": true,
      "work": 15047
    },
    {
      "certificate_hash": "sha256:79165de8e64b0892732f6f8ebb559aca1b6cdbde47960a7ef6bcede9dcae8fb6",
      "challenge_id": "sac-05143",
      "length": 867,
      "ok": true,
      "work": 15687
    },
    {
      "certificate_hash": "sha256:2890a8d511cf2dc792cb1988af08a42641573d2ae2963098215b8db495fcf646",
      "challenge_id": "sac-02109",
      "length": 869,
      "ok": true,
      "work": 17277
    },
    {
      "certificate_hash": "sha256:590193917ac048578c3428b58b675e542e343137dd5ab97b5aecfa7a25b10451",
      "challenge_id": "sac-05991",
      "length": 869,
      "ok": true,
      "work": 15595
    },
    {
      "certificate_hash": "sha256:964f366b15168193bd8b765c0b677219152e56e4f9d5a7172c057d07b02cfd9a",
      "challenge_id": "sac-08623",
      "length": 869,
      "ok": true,
      "work": 21592
    },
    {
      "certificate_hash": "sha256:6550e8078fd0e5ecb947aec72e2d3f32e1c7a6edfb3508501b25502f1085f1cc",
      "challenge_id": "sac-03561",
      "length": 870,
      "ok": true,
      "work": 14556
    },
    {
      "certificate_hash": "sha256:67daf6e02fb1676112c844577f6c61941a5ae4a0212c3496ddb82e7fbdcd8288",
      "challenge_id": "sac-06464",
      "length": 870,
      "ok": true,
      "work": 14027
    },
    {
      "certificate_hash": "sha256:9be7579c3659f1cb7041221a81e962ba3d72c3861962c1338a87a9b8ffe177eb",
      "challenge_id": "sac-07466",
      "length": 870,
      "ok": true,
      "work": 14418
    },
    {
      "certificate_hash": "sha256:b5a243bd87f017428527f5239713103d12de6e7d561a2f425de2428249cd12b5",
      "challenge_id": "sac-05222",
      "length": 873,
      "ok": true,
      "work": 17945
    },
    {
      "certificate_hash": "sha256:e3648f3afe79c72deeab94d2c1ffbffaaa80d8a0b86dfa25039c87e621913623",
      "challenge_id": "sac-09121",
      "length": 873,
      "ok": true,
      "work": 16090
    },
    {
      "certificate_hash": "sha256:927ed114d3563cac6152b360035ad488d137f8add0cb2d14eb1e10c43973f21b",
      "challenge_id": "sac-04520",
      "length": 875,
      "ok": true,
      "work": 17766
    },
    {
      "certificate_hash": "sha256:ea4a9f06d2b1c117fdc0300137e1422814715eedade37ad7b7971c84516e83fc",
      "challenge_id": "sac-03015",
      "length": 879,
      "ok": true,
      "work": 14364
    },
    {
      "certificate_hash": "sha256:4e5c02d80b01a43aa42347b3e8dddf48f63aec33f8debccdbf8d2b22d7faea6a",
      "challenge_id": "sac-03862",
      "length": 882,
      "ok": true,
      "work": 17708
    },
    {
      "certificate_hash": "sha256:86c063089a06f7d0f4e0a53d6f7dfd11e96baa419f0a5700fb4560e5af927267",
      "challenge_id": "sac-02812",
      "length": 883,
      "ok": true,
      "work": 14154
    },
    {
      "certificate_hash": "sha256:14df80b2a010b055181004f1db201aa15d3a988b044f7c9c400994d09f5e07f6",
      "challenge_id": "sac-05606",
      "length": 883,
      "ok": true,
      "work": 15384
    },
    {
      "certificate_hash": "sha256:dfe3e12302bd9a3c88f4d48ecd07e32ea52e83dd61ec31e10bd5359406d2f9f3",
      "challenge_id": "sac-09853",
      "length": 883,
      "ok": true,
      "work": 16187
    },
    {
      "certificate_hash": "sha256:207f90fa0914040de2a96e663b942f72116753d58e71c0478d8a00adb0afb1bb",
      "challenge_id": "sac-04832",
      "length": 886,
      "ok": true,
      "work": 15539
    },
    {
      "certificate_hash": "sha256:0d311ace6c92b857f963dfaf554423ded9776d5d2460df864edeb20cbe314b05",
      "challenge_id": "sac-07186",
      "length": 886,
      "ok": true,
      "work": 15139
    },
    {
      "certificate_hash": "sha256:4d6922c5987a57a3019bd86e4e6cc223be971f3651893b9f4696abf9d09b4c22",
      "challenge_id": "sac-07354",
      "length": 888,
      "ok": true,
      "work": 16280
    },
    {
      "certificate_hash": "sha256:4e7736d0d4dab8701a97c6fc80e9f679348beb8432a334bde81b1022d3204808",
      "challenge_id": "sac-07975",
      "length": 888,
      "ok": true,
      "work": 16106
    },
    {
      "certificate_hash": "sha256:db0d47f46fb151daf187ca372e6829affa98cd6623b5d1c9065812222e806562",
      "challenge_id": "sac-02943",
      "length": 890,
      "ok": true,
      "work": 14415
    },
    {
      "certificate_hash": "sha256:1f0428e79b3d033cd0f969ed945efea8e961f68791b9f7d10322c94f1ce2ec5a",
      "challenge_id": "sac-01965",
      "length": 891,
      "ok": true,
      "work": 16059
    },
    {
      "certificate_hash": "sha256:a6de598986a5548ec242a37c2c33a6be6a463113bbfe429f9351231cd1aee17d",
      "challenge_id": "sac-01810",
      "length": 892,
      "ok": true,
      "work": 15717
    },
    {
      "certificate_hash": "sha256:54a0788685571330a1aed1652324f6dff3163aafd795134ee0278c61c39ac8f4",
      "challenge_id": "sac-10112",
      "length": 892,
      "ok": true,
      "work": 16302
    },
    {
      "certificate_hash": "sha256:03b76d7c8eba33887da73ce0dcd7be35d2a222df50d4f3721ef01fed1046c0bf",
      "challenge_id": "sac-02338",
      "length": 894,
      "ok": true,
      "work": 16254
    },
    {
      "certificate_hash": "sha256:d9c00662f3c75b1cce9fd604138b7deb686e122d3a89ae465c24afcfa6382350",
      "challenge_id": "sac-07162",
      "length": 896,
      "ok": true,
      "work": 14647
    },
    {
      "certificate_hash": "sha256:becc4b8dcc0488320a6b6e847e105ce9c49a49740b7f9ec57dad33e04b0c1db1",
      "challenge_id": "sac-02213",
      "length": 897,
      "ok": true,
      "work": 16569
    },
    {
      "certificate_hash": "sha256:fa6ee9f0031be33c15c68d3aaa3d6b06a1a8fba0cc69fa89dc4b8082f8ce62cb",
      "challenge_id": "sac-01251",
      "length": 899,
      "ok": true,
      "work": 16528
    },
    {
      "certificate_hash": "sha256:4151662e20523fe35db1c236e47a2a2a378fd4f3b3c397bd50d24008f7365d2d",
      "challenge_id": "sac-07295",
      "length": 903,
      "ok": true,
      "work": 18122
    },
    {
      "certificate_hash": "sha256:0877e2633b1bf49e32139d936af206a0b544e5b6358963e97d7f8e138057dc32",
      "challenge_id": "sac-01318",
      "length": 909,
      "ok": true,
      "work": 16250
    },
    {
      "certificate_hash": "sha256:15549a70eff6b5aaed20d7a06abdebdccfc295b17b5b4f44f88050512e64061a",
      "challenge_id": "sac-01392",
      "length": 910,
      "ok": true,
      "work": 15681
    },
    {
      "certificate_hash": "sha256:94c2859a26f4c21ff664b42dcc2efff2f89bc3b5f6c4aac9bf650985a5b76f9c",
      "challenge_id": "sac-09883",
      "length": 910,
      "ok": true,
      "work": 22613
    },
    {
      "certificate_hash": "sha256:967facab54299e8f5fb4c760d34ec0fcc5747bd9a4999e2bb14d877fca361148",
      "challenge_id": "sac-00049",
      "length": 911,
      "ok": true,
      "work": 14957
    },
    {
      "certificate_hash": "sha256:566a996708528b42c17baf6063f38dbf17961f9be03aa52419478e46a19d25de",
      "challenge_id": "sac-00282",
      "length": 912,
      "ok": true,
      "work": 17469
    },
    {
      "certificate_hash": "sha256:1ce101948c8520e68ab20dcaa42d96739e4084b51a5fc41a6ee33fa29c5efba8",
      "challenge_id": "sac-06048",
      "length": 913,
      "ok": true,
      "work": 16893
    },
    {
      "certificate_hash": "sha256:087497878725e709a2c8455187890149a214a1fb04565f0d5fd2223ffed0c694",
      "challenge_id": "sac-02220",
      "length": 914,
      "ok": true,
      "work": 16153
    },
    {
      "certificate_hash": "sha256:b56de9661b457e7da4ede34b1a32bdaf83d843cf73e5e20d23a930c4b6e00dce",
      "challenge_id": "sac-06762",
      "length": 918,
      "ok": true,
      "work": 15070
    },
    {
      "certificate_hash": "sha256:a3b994ffdfec3b5ba0b2faa37646885e9ff74db79624605652d485543421b5f8",
      "challenge_id": "sac-04749",
      "length": 920,
      "ok": true,
      "work": 15085
    },
    {
      "certificate_hash": "sha256:c72bffee08d6a23f603ebd6bbc06b605e99bdb7014af1c59f2a0ab2546bd80bc",
      "challenge_id": "sac-06901",
      "length": 923,
      "ok": true,
      "work": 14978
    },
    {
      "certificate_hash": "sha256:99bad1bbbb096b0ccf25dab463fb0f752c667774638b10486f04e17a84ba36b5",
      "challenge_id": "sac-01970",
      "length": 925,
      "ok": true,
      "work": 16020
    },
    {
      "certificate_hash": "sha256:5d2c55f731ee57d9a0d0149b395cce06acb95736e80075332276673918426c84",
      "challenge_id": "sac-04669",
      "length": 925,
      "ok": true,
      "work": 16471
    },
    {
      "certificate_hash": "sha256:03ef894d15f0f1a5ffda0043bf6bec574704119898a1c066811a96dd82fd3f03",
      "challenge_id": "sac-06638",
      "length": 925,
      "ok": true,
      "work": 17208
    },
    {
      "certificate_hash": "sha256:e72e37f1ce6ac241fa0af6336fc133c721ca1ba5b15115f09aaae70889bc4b7a",
      "challenge_id": "sac-00232",
      "length": 927,
      "ok": true,
      "work": 15995
    },
    {
      "certificate_hash": "sha256:b10b57c6b4a8d0455c559b522772b99881dc08e017e326707e2fbc6c0a87c77b",
      "challenge_id": "sac-03596",
      "length": 930,
      "ok": true,
      "work": 18629
    },
    {
      "certificate_hash": "sha256:6e853d987e8c1386efbe9cecee3188f54ccf8e21169dba959a4dea52513365fb",
      "challenge_id": "sac-02608",
      "length": 931,
      "ok": true,
      "work": 16420
    },
    {
      "certificate_hash": "sha256:9989c9ae46c7749178a28b607a87a36afb85c8d0b6ab3da6462620bac4f1a235",
      "challenge_id": "sac-00833",
      "length": 933,
      "ok": true,
      "work": 15528
    },
    {
      "certificate_hash": "sha256:a71a2481c2381f5e1d03a511aa75bd46c24dfef908eb9abd38dc273e7dfff4fd",
      "challenge_id": "sac-06640",
      "length": 935,
      "ok": true,
      "work": 15252
    },
    {
      "certificate_hash": "sha256:48ed74586342325acbd42d45f7fed302366e65cea19b76eec2f904db53508912",
      "challenge_id": "sac-00101",
      "length": 936,
      "ok": true,
      "work": 15655
    },
    {
      "certificate_hash": "sha256:38a5f54a6d4100b5e5219aabb4673a66703a786959bbedd2ccda9bac50cff6de",
      "challenge_id": "sac-02053",
      "length": 936,
      "ok": true,
      "work": 16543
    },
    {
      "certificate_hash": "sha256:71c3476159c3c9a5098ba2d8b0f3a7c7dc2a15eee057018e0bfc7c3f83adec3a",
      "challenge_id": "sac-10038",
      "length": 937,
      "ok": true,
      "work": 15958
    },
    {
      "certificate_hash": "sha256:ae3601e9dc6e7961208526bee2b259df161cd8d37180a23d44da1542cb0ed21b",
      "challenge_id": "sac-04816",
      "length": 938,
      "ok": true,
      "work": 15106
    },
    {
      "certificate_hash": "sha256:5598e42b00577d14a28880b7f7d0a13b3df906a52e28e6f5f2e6844f8647581e",
      "challenge_id": "sac-03474",
      "length": 940,
      "ok": true,
      "work": 16776
    },
    {
      "certificate_hash": "sha256:10083ec8ed743819528236a4017d11653e8737a3bf1d659edad472f93596594e",
      "challenge_id": "sac-00483",
      "length": 941,
      "ok": true,
      "work": 17289
    },
    {
      "certificate_hash": "sha256:81d754bb9e5666da6475ecab1bd41502e6ad9622f2e38ad26c000d184f2fcc6c",
      "challenge_id": "sac-05197",
      "length": 942,
      "ok": true,
      "work": 16756
    },
    {
      "certificate_hash": "sha256:f5ea2596b411f55bd91ac0e5228abfba21f7aa2cb4c4b43621fd5ed8aa233809",
      "challenge_id": "sac-04263",
      "length": 944,
      "ok": true,
      "work": 17818
    },
    {
      "certificate_hash": "sha256:1a6d2118e3358150cde3ad1429e55af12b4d3f4b88170deb79c838ae10483e19",
      "challenge_id": "sac-02147",
      "length": 947,
      "ok": true,
      "work": 16089
    },
    {
      "certificate_hash": "sha256:8f226f706da70d6772859f5ba04cff816bd69053f97fba5970e69925c15cdaf6",
      "challenge_id": "sac-08638",
      "length": 948,
      "ok": true,
      "work": 17334
    },
    {
      "certificate_hash": "sha256:81b91e97ff02bc3039ba281d176b6bf6b3a80a3221900b207b92a2bb81ae7379",
      "challenge_id": "sac-00121",
      "length": 949,
      "ok": true,
      "work": 15970
    },
    {
      "certificate_hash": "sha256:667876baac98920963b934a5792065c33306673c0b2e49e97670d424e7b0a9cc",
      "challenge_id": "sac-08510",
      "length": 949,
      "ok": true,
      "work": 15538
    },
    {
      "certificate_hash": "sha256:4ad14db97de14e80868c3235c61170efa5024809df3892c8c9f0d837e2223297",
      "challenge_id": "sac-01744",
      "length": 951,
      "ok": true,
      "work": 17951
    },
    {
      "certificate_hash": "sha256:4bb0df763515d51ec03168319e9140be11c8c33ffdf965bd15d126d4e5787909",
      "challenge_id": "sac-08900",
      "length": 956,
      "ok": true,
      "work": 17183
    },
    {
      "certificate_hash": "sha256:a737e36b65d9e4f69184d0842bcf499a7a398105e432b08bc166edc2c092b567",
      "challenge_id": "sac-09168",
      "length": 958,
      "ok": true,
      "work": 16148
    },
    {
      "certificate_hash": "sha256:d496e98184586c678c0de204226e3d649a2f6f0347bc4756a7f41e3a239b1d0e",
      "challenge_id": "sac-00623",
      "length": 968,
      "ok": true,
      "work": 16066
    },
    {
      "certificate_hash": "sha256:68b75b701326b261a0cd44cdc51c0d118cd6bac3736b2bece88aee0d33a6604b",
      "challenge_id": "sac-05613",
      "length": 968,
      "ok": true,
      "work": 16091
    },
    {
      "certificate_hash": "sha256:bf116f81201f09cbeb8d9ff1c24c06d1eb0041c6cef5164f1c7399501569b8e2",
      "challenge_id": "sac-05310",
      "length": 971,
      "ok": true,
      "work": 20292
    },
    {
      "certificate_hash": "sha256:2614ff55d75ff2fa66dc2354fb155d6578eb63f048ad3779df93f5493bc21551",
      "challenge_id": "sac-04494",
      "length": 972,
      "ok": true,
      "work": 17703
    },
    {
      "certificate_hash": "sha256:85aee8221c20b98245c166ea042b75cfc1105147026e034d9d6874cccda8c107",
      "challenge_id": "sac-09709",
      "length": 973,
      "ok": true,
      "work": 24040
    },
    {
      "certificate_hash": "sha256:3daa7e5e5b6069c3a3f8c0cb34da7c29a75a68edb61276c14f6b2fee3acdaedd",
      "challenge_id": "sac-05434",
      "length": 977,
      "ok": true,
      "work": 15947
    },
    {
      "certificate_hash": "sha256:aef00e870b12a32bdb11425edb7f40d55f6cad247ada30a85c85329eb8dd02a2",
      "challenge_id": "sac-02587",
      "length": 981,
      "ok": true,
      "work": 16745
    },
    {
      "certificate_hash": "sha256:822402d48b238aa1f63e79354567b353ebc3d2049343f196958f4de8eb1c35e9",
      "challenge_id": "sac-02169",
      "length": 983,
      "ok": true,
      "work": 17930
    },
    {
      "certificate_hash": "sha256:9943cb83279f3635eb118892f73e11e6d90d8c7839307f4ab6cbb5e753c41dd0",
      "challenge_id": "sac-01623",
      "length": 984,
      "ok": true,
      "work": 17637
    },
    {
      "certificate_hash": "sha256:39d521b1280cdafffda954a3ac4fa869532a5f2546e39a371959a2401e6def21",
      "challenge_id": "sac-09342",
      "length": 986,
      "ok": true,
      "work": 16530
    },
    {
      "certificate_hash": "sha256:30c7a061cd47388fc4471a34d6c6eb686d0bc8fc3e9da36a14239cf1f35c6c36",
      "challenge_id": "sac-09550",
      "length": 986,
      "ok": true,
      "work": 16257
    },
    {
      "certificate_hash": "sha256:1156c6d3d9728586b60e6b614018d3395a50e21e4d2d0f4398bfea08652c95b2",
      "challenge_id": "sac-00908",
      "length": 989,
      "ok": true,
      "work": 17343
    },
    {
      "certificate_hash": "sha256:4cd3d1447de56ee1b46875befbdffa50c806f4b9efd6464678b055eba4f78c1b",
      "challenge_id": "sac-05869",
      "length": 990,
      "ok": true,
      "work": 17415
    },
    {
      "certificate_hash": "sha256:a3e94246052df1dd5f962aba7c080e3fb9cc182be8c443cbd30a9c7cd2a412cb",
      "challenge_id": "sac-02704",
      "length": 991,
      "ok": true,
      "work": 17374
    },
    {
      "certificate_hash": "sha256:11a17a06baa039ade8f0b350d4734366a4ec16849cad86f3c3b458760ce7a6db",
      "challenge_id": "sac-03926",
      "length": 994,
      "ok": true,
      "work": 24931
    },
    {
      "certificate_hash": "sha256:64f769337b2bd124bf170d1ecd727e2d0d4dee5a1f51d9719aa102aae656506a",
      "challenge_id": "sac-05942",
      "length": 995,
      "ok": true,
      "work": 18737
    },
    {
      "certificate_hash": "sha256:3bd273eb14319505a775332201bc8d508f3d7ea2da605d6f7dbce3076587f958",
      "challenge_id": "sac-08788",
      "length": 997,
      "ok": true,
      "work": 18219
    },
    {
      "certificate_hash": "sha256:0ce124ba368a00c42fabd336b0b625f0507b9dc4804c857010dee735bfd399f0",
      "challenge_id": "sac-06814",
      "length": 999,
      "ok": true,
      "work": 16266
    },
    {
      "certificate_hash": "sha256:60e3bf1dc7b274077be60af2ae93eb582d286f0d94786065e789bcb87215f142",
      "challenge_id": "sac-01907",
      "length": 1002,
      "ok": true,
      "work": 17528
    },
    {
      "certificate_hash": "sha256:a393acc637deeac0a903f1b173007af9b269bbcfa3f3bdb60fc101a393cfe4a7",
      "challenge_id": "sac-07264",
      "length": 1002,
      "ok": true,
      "work": 30516
    },
    {
      "certificate_hash": "sha256:5d30ced58dab75c1ce2ba54697d45af2dd643aea87bb255392d46941f1bb90f4",
      "challenge_id": "sac-10106",
      "length": 1002,
      "ok": true,
      "work": 17390
    },
    {
      "certificate_hash": "sha256:7e46a99f41e1898c77d4c22c275badfa5c1a72a84aee64307b293f93d3a63e65",
      "challenge_id": "sac-06139",
      "length": 1004,
      "ok": true,
      "work": 17095
    },
    {
      "certificate_hash": "sha256:d1e3fe5da9042ef972bc8b5f0651546aad44a70ee1f3764af57c7a45435bb5c4",
      "challenge_id": "sac-07705",
      "length": 1004,
      "ok": true,
      "work": 16765
    },
    {
      "certificate_hash": "sha256:2de823ce11167a3b97dfd1451a574ddf32f0611a458007d9df23b779db3245e7",
      "challenge_id": "sac-05697",
      "length": 1007,
      "ok": true,
      "work": 16429
    },
    {
      "certificate_hash": "sha256:ea9ee0fd7ae95e679b6fba58a525438e4d19ac612896ea4c26fba0f625e5fe00",
      "challenge_id": "sac-07731",
      "length": 1012,
      "ok": true,
      "work": 19138
    },
    {
      "certificate_hash": "sha256:41cf96a5e8b03816efb157eb8248b67f6432d8b3bc17506ec4c320a66b5865dd",
      "challenge_id": "sac-03781",
      "length": 1013,
      "ok": true,
      "work": 18616
    },
    {
      "certificate_hash": "sha256:212fbe43444bdef35fabad455bc1b2f51d237fe45e2ee24abf85f052a13d4751",
      "challenge_id": "sac-10007",
      "length": 1013,
      "ok": true,
      "work": 17346
    },
    {
      "certificate_hash": "sha256:c4194a54b9b94dad6afdab2d53fdfdb4dc040c0ba28913c10981d001204a7da2",
      "challenge_id": "sac-06908",
      "length": 1014,
      "ok": true,
      "work": 17939
    },
    {
      "certificate_hash": "sha256:c686965853f8f3360f446b9b281a5c62f190ac0195157f86e96043b43cec8cf2",
      "challenge_id": "sac-07504",
      "length": 1016,
      "ok": true,
      "work": 17230
    },
    {
      "certificate_hash": "sha256:ee8b8d2ab51711fb86254443fd7ca16a78d87579a5e8e9f6b1faa8235271c7f2",
      "challenge_id": "sac-03790",
      "length": 1018,
      "ok": true,
      "work": 17028
    },
    {
      "certificate_hash": "sha256:a4addad35f857d07cfd3c024ab39b51834328b8c0d1160d3fdc4e4f8f3846530",
      "challenge_id": "sac-00879",
      "length": 1031,
      "ok": true,
      "work": 18673
    },
    {
      "certificate_hash": "sha256:391f9bf38cd62eea61f7851a02bb0266d1be220939415a2f4922f30dcf324303",
      "challenge_id": "sac-04644",
      "length": 1031,
      "ok": true,
      "work": 23360
    },
    {
      "certificate_hash": "sha256:31c6d67ab33dd13f0276067f9830b89ebf859cd9bff249bcf581bcb878a904ae",
      "challenge_id": "sac-04966",
      "length": 1031,
      "ok": true,
      "work": 16916
    },
    {
      "certificate_hash": "sha256:ee38b577c69ba38f00fd3d81f54ff093b709d96131016f4ba060e5205dfaa21f",
      "challenge_id": "sac-06296",
      "length": 1032,
      "ok": true,
      "work": 17225
    },
    {
      "certificate_hash": "sha256:105733a434c269768da09d3ee38d37264bfd60ccd73fcdc103da7f2dc77f50b0",
      "challenge_id": "sac-02047",
      "length": 1034,
      "ok": true,
      "work": 17427
    },
    {
      "certificate_hash": "sha256:32e9944a010ffbc2b809a4fa3b049135470b86f643c8726bbc4d4a1cb5cc1d23",
      "challenge_id": "sac-05382",
      "length": 1034,
      "ok": true,
      "work": 16906
    },
    {
      "certificate_hash": "sha256:2348ae9678616c91d97e4fe4d0ad78c28fef2da18c503881dad3c04ce2712173",
      "challenge_id": "sac-10024",
      "length": 1034,
      "ok": true,
      "work": 19088
    },
    {
      "certificate_hash": "sha256:94770078b4cd0444c750dd19d964b19e5d4309afc4251e0bbdf5db7304e07573",
      "challenge_id": "sac-01891",
      "length": 1038,
      "ok": true,
      "work": 17801
    },
    {
      "certificate_hash": "sha256:891ef8a64c91dde57dd379e8817f95bf6fa2bc6b5e7ef2060004ab82605c919f",
      "challenge_id": "sac-08063",
      "length": 1038,
      "ok": true,
      "work": 18765
    },
    {
      "certificate_hash": "sha256:5046c064b009ff4309bcc6675118b23bcaeeedfa3935f9b7cead283984559424",
      "challenge_id": "sac-03046",
      "length": 1039,
      "ok": true,
      "work": 20814
    },
    {
      "certificate_hash": "sha256:f745d44b6db9bcd9f1cbf779a9873d2a86f8cf8a3b0a69e4c1c6cbbb0cb5f864",
      "challenge_id": "sac-04518",
      "length": 1044,
      "ok": true,
      "work": 17516
    },
    {
      "certificate_hash": "sha256:6fb481e062405e19c01664f85d3586d1d6913f2958ace31f0a5a8ba6a0642a93",
      "challenge_id": "sac-07208",
      "length": 1048,
      "ok": true,
      "work": 17486
    },
    {
      "certificate_hash": "sha256:ef5e9aff60c84e036e0b2e5ffb2a4ffc47acd7ca8ac7b682e67863c58baabf13",
      "challenge_id": "sac-09794",
      "length": 1049,
      "ok": true,
      "work": 17647
    },
    {
      "certificate_hash": "sha256:f13f55aa6cd6c99ff5b7c5acb70e8128a0f3e001d092c77682000d552546fb06",
      "challenge_id": "sac-06463",
      "length": 1050,
      "ok": true,
      "work": 17869
    },
    {
      "certificate_hash": "sha256:e5fabaea4c3a36b31d9668367ecfbaaf50a9ea53e08e56d2ebe9bfdca4c2e7cc",
      "challenge_id": "sac-07836",
      "length": 1052,
      "ok": true,
      "work": 19013
    },
    {
      "certificate_hash": "sha256:6adb720d5d4ba750fbe38cc8de39de40cd4249fc17a30dbce8e04c33db944c37",
      "challenge_id": "sac-06356",
      "length": 1055,
      "ok": true,
      "work": 19537
    },
    {
      "certificate_hash": "sha256:dc368635fa4ef908f555b43b9545e8e2e9d1a5086a83e0b273c9f3ef64aa2316",
      "challenge_id": "sac-00226",
      "length": 1056,
      "ok": true,
      "work": 18430
    },
    {
      "certificate_hash": "sha256:cafebafcf73779ff64abeb5b0089c20dbaed391d79ab444eaefd108b93d40abf",
      "challenge_id": "sac-03577",
      "length": 1057,
      "ok": true,
      "work": 19857
    },
    {
      "certificate_hash": "sha256:ccee8b1c5bd4029f167d6a9c241034942d1f9c6bf78b10a06af1c8ed449bbdf0",
      "challenge_id": "sac-03731",
      "length": 1059,
      "ok": true,
      "work": 18907
    },
    {
      "certificate_hash": "sha256:baa7b37cf73b4be184b65d9c5266c4ec5718957a8af7fa7e2b91d57265af99ad",
      "challenge_id": "sac-03905",
      "length": 1059,
      "ok": true,
      "work": 18311
    },
    {
      "certificate_hash": "sha256:e361bfecfa1b5e3aa0625fd435e564ae6dc280aec14f22e65e23307e54252875",
      "challenge_id": "sac-06558",
      "length": 1059,
      "ok": true,
      "work": 17226
    },
    {
      "certificate_hash": "sha256:ef077db03dd28b4081e0e0e775851bb3c8170f69a341694871554417e3982b24",
      "challenge_id": "sac-00159",
      "length": 1060,
      "ok": true,
      "work": 18015
    },
    {
      "certificate_hash": "sha256:cf3a4c41f4652f70a176571c5ef0093ba760d249899f683b55a288b6ea703fc5",
      "challenge_id": "sac-02770",
      "length": 1061,
      "ok": true,
      "work": 17853
    },
    {
      "certificate_hash": "sha256:ca338994f9f84d175928f0db228238a67c5c1344bffc8fc7c1e06724e2f37de6",
      "challenge_id": "sac-06608",
      "length": 1064,
      "ok": true,
      "work": 18778
    },
    {
      "certificate_hash": "sha256:85eaf3a5e0c6ef8ff0b0f93ad4ebda2510dabcea5171d1325885e12186c765b1",
      "challenge_id": "sac-07267",
      "length": 1065,
      "ok": true,
      "work": 17670
    },
    {
      "certificate_hash": "sha256:ccdd0473114639e6e7448e6d878dba5985dc5a3bb0463028a277b41dfd6c0a49",
      "challenge_id": "sac-04154",
      "length": 1066,
      "ok": true,
      "work": 26400
    },
    {
      "certificate_hash": "sha256:483896a727281a0d3b1b6ca3aa576f1277d5fdfccec7b749aecd22ac81086dea",
      "challenge_id": "sac-10089",
      "length": 1067,
      "ok": true,
      "work": 22417
    },
    {
      "certificate_hash": "sha256:14987f01a32e55caf540e1a27c2de90746051337f0e703a89942fe67267d4412",
      "challenge_id": "sac-04298",
      "length": 1068,
      "ok": true,
      "work": 18975
    },
    {
      "certificate_hash": "sha256:3802f1f3f8fa2074ba941689ed1e3774d3d2b0e6db04535835679a14600e23f4",
      "challenge_id": "sac-09664",
      "length": 1073,
      "ok": true,
      "work": 17902
    },
    {
      "certificate_hash": "sha256:e20c4a6f11aac75e145fc3b040346d5b83d2dd5251f36a31ddb75fcaf3551ce0",
      "challenge_id": "sac-00550",
      "length": 1077,
      "ok": true,
      "work": 22066
    },
    {
      "certificate_hash": "sha256:419a58c26c6e346b6a3c30dcf6d4f296f22d747abf1b2890d2b73e8b0b800c26",
      "challenge_id": "sac-04030",
      "length": 1078,
      "ok": true,
      "work": 19058
    },
    {
      "certificate_hash": "sha256:6d6e3f23636b5650710f7edf16635b696f9997267f7788a1af32e8963d197bba",
      "challenge_id": "sac-00995",
      "length": 1083,
      "ok": true,
      "work": 20067
    },
    {
      "certificate_hash": "sha256:3dcd147e275142bb47c42ad873d62ba32424537cc3b22a708ce4415d21cc7c42",
      "challenge_id": "sac-00677",
      "length": 1086,
      "ok": true,
      "work": 23267
    },
    {
      "certificate_hash": "sha256:d1a711f23625d36267622070c8c755204806a5e5f06f6cefe9d4643cd675695e",
      "challenge_id": "sac-05630",
      "length": 1089,
      "ok": true,
      "work": 20101
    },
    {
      "certificate_hash": "sha256:9413284da58ce7ef986f4b38fdaea8affb77c51bbe0a01990b1b1a200350a6b3",
      "challenge_id": "sac-05530",
      "length": 1090,
      "ok": true,
      "work": 17252
    },
    {
      "certificate_hash": "sha256:960c778f5835e29ea251906dab2937d56c0005a07d073ab94887125068cf920c",
      "challenge_id": "sac-04974",
      "length": 1093,
      "ok": true,
      "work": 18761
    },
    {
      "certificate_hash": "sha256:cb67cd6fe3a70ba3995d06a6b48aa6b5e38be55fca3b765fc59be4c2d23c6c76",
      "challenge_id": "sac-09254",
      "length": 1093,
      "ok": true,
      "work": 19609
    },
    {
      "certificate_hash": "sha256:8fb1898d30f92af309730c0df005012ede29d43c07a14bf89cf279bce8e5a3f6",
      "challenge_id": "sac-04341",
      "length": 1094,
      "ok": true,
      "work": 19579
    },
    {
      "certificate_hash": "sha256:f3b2005cbd82da4e68395b8b554bc98ff8aa68eb5cc16b876f80742110ae6e06",
      "challenge_id": "sac-09106",
      "length": 1095,
      "ok": true,
      "work": 20258
    },
    {
      "certificate_hash": "sha256:22ac694c1bde8767f8dd8e9e0a734bf89959fd9772d568443ad515ed72c7969b",
      "challenge_id": "sac-01945",
      "length": 1098,
      "ok": true,
      "work": 18836
    },
    {
      "certificate_hash": "sha256:f26edc12247d1da30f9e41e32760552858ff2d9872e8a6df6c5ebe8bfe7553ba",
      "challenge_id": "sac-07353",
      "length": 1103,
      "ok": true,
      "work": 18706
    },
    {
      "certificate_hash": "sha256:171ff87e743cd5363477bbbc837119bb687037753e44fa1d96020e16dff4d6c2",
      "challenge_id": "sac-00034",
      "length": 1105,
      "ok": true,
      "work": 18299
    },
    {
      "certificate_hash": "sha256:250979c40c8e774d97b62c7b2fc769ee8bcf738dbd4a2fd2b005e67defa04437",
      "challenge_id": "sac-09159",
      "length": 1105,
      "ok": true,
      "work": 21420
    },
    {
      "certificate_hash": "sha256:035fa83a209156311af2ad597ee0ecde7a6c9895916b869993b0ce5176c697b6",
      "challenge_id": "sac-09927",
      "length": 1106,
      "ok": true,
      "work": 21174
    },
    {
      "certificate_hash": "sha256:c8b9c30e21c72a64ada063c0528a23d587dde1582539b23a0c0bef42df076a21",
      "challenge_id": "sac-08728",
      "length": 1112,
      "ok": true,
      "work": 19588
    },
    {
      "certificate_hash": "sha256:3881a812c7945b6198ce6582d0ca7549c99801a6e1ae8657b4dd27f88cee3abb",
      "challenge_id": "sac-09009",
      "length": 1113,
      "ok": true,
      "work": 19852
    },
    {
      "certificate_hash": "sha256:6a10950d860c113291128a199a2252208e093af79005855a9917f23d4c2ca47f",
      "challenge_id": "sac-06491",
      "length": 1114,
      "ok": true,
      "work": 18334
    },
    {
      "certificate_hash": "sha256:ceccb08949c8712db67fc7c2ffad49212e3f9aacda014535bea6dea5dd4557b1",
      "challenge_id": "sac-03182",
      "length": 1116,
      "ok": true,
      "work": 25828
    },
    {
      "certificate_hash": "sha256:61285e75cfb2b14c0d8ba2f74b3f6bc4456fad6cacddd0a8daca514101d339ba",
      "challenge_id": "sac-01111",
      "length": 1119,
      "ok": true,
      "work": 20686
    },
    {
      "certificate_hash": "sha256:aab46676877a9ee63410c4c387ced31f45cb63d21bb5917215706158525c0cf9",
      "challenge_id": "sac-06421",
      "length": 1126,
      "ok": true,
      "work": 20636
    },
    {
      "certificate_hash": "sha256:ba717940bd297dc60f96b52a883f4e36cd6d425ef5c723757451b5e1955de154",
      "challenge_id": "sac-06823",
      "length": 1127,
      "ok": true,
      "work": 19525
    },
    {
      "certificate_hash": "sha256:02e682b264f047d9ff920a8f0cd69da1a772896beb961d47be8a8fbd026fbcb0",
      "challenge_id": "sac-09185",
      "length": 1130,
      "ok": true,
      "work": 19338
    },
    {
      "certificate_hash": "sha256:1a35f8985caa063ddb61e985ef36e6efe9216ef77aa9bf0d579fd9cceac7735e",
      "challenge_id": "sac-02731",
      "length": 1132,
      "ok": true,
      "work": 20094
    },
    {
      "certificate_hash": "sha256:b8794d489e1f625d2adef9782d10e3feaaaa6442da3b352b8237163b3ea0fa3d",
      "challenge_id": "sac-02410",
      "length": 1136,
      "ok": true,
      "work": 19371
    },
    {
      "certificate_hash": "sha256:3368ac856272b1d8035a0e19afd56f0140a949e9a094154f467e50ff8d96cffc",
      "challenge_id": "sac-00267",
      "length": 1137,
      "ok": true,
      "work": 18185
    },
    {
      "certificate_hash": "sha256:759c37cd9f2d64f5018f18a668c22fed587b42bfcdcca90deaa0d6a0b3f49515",
      "challenge_id": "sac-02993",
      "length": 1140,
      "ok": true,
      "work": 18759
    },
    {
      "certificate_hash": "sha256:9e31e297833bfc553382b1104f9b062ba91fcf6a07c1b067d66e7f585c19c057",
      "challenge_id": "sac-02028",
      "length": 1144,
      "ok": true,
      "work": 19361
    },
    {
      "certificate_hash": "sha256:97dd8627a864aff0b0139976093f3bf646726eac41f74d8410998c882319e7f1",
      "challenge_id": "sac-08318",
      "length": 1144,
      "ok": true,
      "work": 19315
    },
    {
      "certificate_hash": "sha256:915ed27651f6cd4ed5afb30d03aaf71bfc9e17d52a264bef82a57bfdec4afc96",
      "challenge_id": "sac-06130",
      "length": 1146,
      "ok": true,
      "work": 25561
    },
    {
      "certificate_hash": "sha256:291d0e2cacc84904dd1e2b2be33573e4f6698017c9607bd12e381314af44a411",
      "challenge_id": "sac-01859",
      "length": 1147,
      "ok": true,
      "work": 20702
    },
    {
      "certificate_hash": "sha256:3fae3084013a6ded4863e4affacf415e4dd471504d5f958645d2283913690a42",
      "challenge_id": "sac-03688",
      "length": 1148,
      "ok": true,
      "work": 24109
    },
    {
      "certificate_hash": "sha256:a47848f1ea95384d776f409630fe21d6b91c77ad2e1560aa0457e205688e562a",
      "challenge_id": "sac-06755",
      "length": 1148,
      "ok": true,
      "work": 19743
    },
    {
      "certificate_hash": "sha256:a589ee9e5caa176478c17c0738c5b28c8e01c70beea90d5746f1567098bb0072",
      "challenge_id": "sac-09235",
      "length": 1148,
      "ok": true,
      "work": 18693
    },
    {
      "certificate_hash": "sha256:fd2132bc4a020f82b319c4dfb3ea99aab576ba6b5fdc74f6e205fe4083afcf66",
      "challenge_id": "sac-07385",
      "length": 1149,
      "ok": true,
      "work": 23857
    },
    {
      "certificate_hash": "sha256:1e4e52507ae7901ab8d7c31a272ed041640976c230b16328403677fb4f3b2d82",
      "challenge_id": "sac-04810",
      "length": 1151,
      "ok": true,
      "work": 20360
    },
    {
      "certificate_hash": "sha256:4da5e66d9b61c0efa3afbcdef56fb491b1b5ddfd8ffcc85601a9c3831d079627",
      "challenge_id": "sac-01968",
      "length": 1157,
      "ok": true,
      "work": 24886
    },
    {
      "certificate_hash": "sha256:69f2e7b3e3b0d774df410e009c7d620bb9c1694c6030cc48ab82d7b379ec6983",
      "challenge_id": "sac-05273",
      "length": 1158,
      "ok": true,
      "work": 21180
    },
    {
      "certificate_hash": "sha256:703cabf70cbb3ec80d764b44a91c2c14bd01f8987192be9521d9a03f568940a0",
      "challenge_id": "sac-04086",
      "length": 1159,
      "ok": true,
      "work": 18414
    },
    {
      "certificate_hash": "sha256:fb6a279c9237022b38b540ee43b6f10d51a4a34f3783bdd4889dd425a38376f9",
      "challenge_id": "sac-02655",
      "length": 1161,
      "ok": true,
      "work": 19893
    },
    {
      "certificate_hash": "sha256:4b10c5854545cccb32223a4348ee1e2a3fa6c54a50eba70a401a19b71f3a248a",
      "challenge_id": "sac-04611",
      "length": 1162,
      "ok": true,
      "work": 19270
    },
    {
      "certificate_hash": "sha256:676a979045d385c4b2a2744e7cf905850ddb5bda98911d72446ee3514e6d57c1",
      "challenge_id": "sac-09025",
      "length": 1164,
      "ok": true,
      "work": 19713
    },
    {
      "certificate_hash": "sha256:d0870db0a171018eb2f1c7079ee8dffa699c13133cdaf74dbaac83270411a74a",
      "challenge_id": "sac-03162",
      "length": 1168,
      "ok": true,
      "work": 19718
    },
    {
      "certificate_hash": "sha256:c0bf83b2c2ee5c7d1d5434ee027d7f184165a9d63e330e1503b47c016aeea7dc",
      "challenge_id": "sac-07341",
      "length": 1170,
      "ok": true,
      "work": 21155
    },
    {
      "certificate_hash": "sha256:f417991739ad0073e9187dd60159af0973054f7b843c907dac9bef883f588749",
      "challenge_id": "sac-01404",
      "length": 1171,
      "ok": true,
      "work": 20442
    },
    {
      "certificate_hash": "sha256:376c20a6d5668d94e3f4011b10aa8c6a33f24be3b16ec8215a95a9a40050b501",
      "challenge_id": "sac-03221",
      "length": 1177,
      "ok": true,
      "work": 19669
    },
    {
      "certificate_hash": "sha256:1b87338bf68b9eb104e56eafc9e9ddc509a484373308441e8afdd2ca404b271e",
      "challenge_id": "sac-08607",
      "length": 1177,
      "ok": true,
      "work": 19429
    },
    {
      "certificate_hash": "sha256:2fe31cac8f44ffd0f5186ebd03f74678095ce040cf82ed7e806446fa587e5429",
      "challenge_id": "sac-07706",
      "length": 1178,
      "ok": true,
      "work": 20309
    },
    {
      "certificate_hash": "sha256:d0d16135328029a4ac0a3496aae36f9339e16189cc2f36fdf852ef3dda8744bd",
      "challenge_id": "sac-05126",
      "length": 1179,
      "ok": true,
      "work": 19661
    },
    {
      "certificate_hash": "sha256:6cf7483402b5644cd7e957d7301a0fa24e9de75a578f63d97fb68d7022f75962",
      "challenge_id": "sac-09936",
      "length": 1180,
      "ok": true,
      "work": 19868
    },
    {
      "certificate_hash": "sha256:2c072415e4fd66661c27fc5aec6c915596deb0d2eba2302626681532075a8e40",
      "challenge_id": "sac-03834",
      "length": 1183,
      "ok": true,
      "work": 23461
    },
    {
      "certificate_hash": "sha256:ad0142cee5e7f9eff5cd7d89c45d5b2b6054fb8e62d22e25d6ccecb11770a458",
      "challenge_id": "sac-02925",
      "length": 1184,
      "ok": true,
      "work": 25417
    },
    {
      "certificate_hash": "sha256:8ee6e5a480bbf316f46c1f032555754d5ae000aefafe41ff35811c86ca64b203",
      "challenge_id": "sac-06844",
      "length": 1184,
      "ok": true,
      "work": 20454
    },
    {
      "certificate_hash": "sha256:7011ca2a5d427e55d713ff47e1da7d64d7aeefdb0942d1cfbb504c8081b3da6b",
      "challenge_id": "sac-07509",
      "length": 1185,
      "ok": true,
      "work": 20112
    },
    {
      "certificate_hash": "sha256:de3adddf820907f32e44c090b2f95843c2e97d879ed13a9ca6b1cd698db28d07",
      "challenge_id": "sac-01611",
      "length": 1187,
      "ok": true,
      "work": 20018
    },
    {
      "certificate_hash": "sha256:1e3ec6266a387b8d25f27b62017330569a88f25587ceea6f605828ceff25aba4",
      "challenge_id": "sac-00364",
      "length": 1190,
      "ok": true,
      "work": 25874
    },
    {
      "certificate_hash": "sha256:6a6c3ef91a156a6891446d1f5e74ea320b654da24b306ad8fb58aad98a62d882",
      "challenge_id": "sac-00396",
      "length": 1194,
      "ok": true,
      "work": 20006
    },
    {
      "certificate_hash": "sha256:abb5e4893d18380322249e1da30bc4f0d8b14a3d6d0540fa6949506d07ec17fc",
      "challenge_id": "sac-02871",
      "length": 1196,
      "ok": true,
      "work": 20332
    },
    {
      "certificate_hash": "sha256:5236c57216d09a0b7958d3b51a139a414bf420dcd3abb6da34334314215b4fa3",
      "challenge_id": "sac-02660",
      "length": 1197,
      "ok": true,
      "work": 20658
    },
    {
      "certificate_hash": "sha256:2338a42287fce52ead68946080909c020aa3e130908d14b188fd6e31ef74404b",
      "challenge_id": "sac-07596",
      "length": 1198,
      "ok": true,
      "work": 22617
    },
    {
      "certificate_hash": "sha256:00d868a77d0dfecd452880f9b5f35a24f1ecf6fca7949797cb4da9c7c50b4ffa",
      "challenge_id": "sac-08377",
      "length": 1200,
      "ok": true,
      "work": 19744
    },
    {
      "certificate_hash": "sha256:89d2865c78c86e48947a55514f99cd8688d949caccd8ff8c720f6b5f6553a47f",
      "challenge_id": "sac-00747",
      "length": 1202,
      "ok": true,
      "work": 22465
    },
    {
      "certificate_hash": "sha256:cf18f98288c56f8ce319db7a4089ef2c74f9fcb1bf17ba2f6cd57fa4a11619b3",
      "challenge_id": "sac-04782",
      "length": 1202,
      "ok": true,
      "work": 21220
    },
    {
      "certificate_hash": "sha256:2d654288963970c869d1117f9af6146e500d67f8ddf0ef81344ceaf81e2d398e",
      "challenge_id": "sac-04910",
      "length": 1203,
      "ok": true,
      "work": 22756
    },
    {
      "certificate_hash": "sha256:97d22510a8c4b3c658ab1e083a1c55ffa36423ef2c618b2864b5d028c93b2a67",
      "challenge_id": "sac-00607",
      "length": 1208,
      "ok": true,
      "work": 21561
    },
    {
      "certificate_hash": "sha256:316ef7124241503d74a9ce80376a9ac76d4651658d52acba602019400b42f75a",
      "challenge_id": "sac-03463",
      "length": 1211,
      "ok": true,
      "work": 22733
    },
    {
      "certificate_hash": "sha256:d7156816fac629fce5b7a12be1c425739d2258e047c49836b690d39dfb3b4ae5",
      "challenge_id": "sac-00195",
      "length": 1215,
      "ok": true,
      "work": 20975
    },
    {
      "certificate_hash": "sha256:cf7b228bfcaf621324b899f205c7baa0f387c0e450f3d50ef62e3c23fd00d5cb",
      "challenge_id": "sac-04505",
      "length": 1219,
      "ok": true,
      "work": 22664
    },
    {
      "certificate_hash": "sha256:c1e369faddc200524c398a3a552d9936f46d709cf62ce237f0e364d873959ed9",
      "challenge_id": "sac-07343",
      "length": 1222,
      "ok": true,
      "work": 22923
    },
    {
      "certificate_hash": "sha256:5e4a86bdff9f43cfb2c4209ccfcc4c17eab262069a013e9f6b31a2933eaebed8",
      "challenge_id": "sac-03912",
      "length": 1224,
      "ok": true,
      "work": 20771
    },
    {
      "certificate_hash": "sha256:614fd1bbfabc3c0871c3ed99b6291bb09b5bde50e03a08af0ff839dbddafcc7e",
      "challenge_id": "sac-06219",
      "length": 1225,
      "ok": true,
      "work": 22958
    },
    {
      "certificate_hash": "sha256:c3f46d4f7f309d999ad92d504261e0ad728c22fadd61a23c54909c34cf12fc34",
      "challenge_id": "sac-00028",
      "length": 1227,
      "ok": true,
      "work": 20439
    },
    {
      "certificate_hash": "sha256:ba48453e8bcfa161de2c6513f89ead7390caeba7895163c365a726f28405f46e",
      "challenge_id": "sac-08050",
      "length": 1227,
      "ok": true,
      "work": 20607
    },
    {
      "certificate_hash": "sha256:e313ff91b224550443ab405f1a2b14bb8839742cab876913ccbb43241cf1e4f4",
      "challenge_id": "sac-03745",
      "length": 1228,
      "ok": true,
      "work": 22286
    },
    {
      "certificate_hash": "sha256:e0260ae273cc3683cf7a7f83a4a964a8199ec0bf5e0a097d4dfafa07bd3e8946",
      "challenge_id": "sac-04307",
      "length": 1232,
      "ok": true,
      "work": 20617
    },
    {
      "certificate_hash": "sha256:1327e6c70010e49085c41f2d9ff64fcf6e2936f22bdafa5f27d7270274df50f5",
      "challenge_id": "sac-00985",
      "length": 1234,
      "ok": true,
      "work": 21812
    },
    {
      "certificate_hash": "sha256:ea669037e009bcce1fc0a3adbf2363e2e8f2abd01ef2a0ab10da765581ad542f",
      "challenge_id": "sac-04083",
      "length": 1235,
      "ok": true,
      "work": 22815
    },
    {
      "certificate_hash": "sha256:3bbfb5b30504c8f8e8bd9d462f78847e7ff8bf0b812d1a7608c1981039f5f4b0",
      "challenge_id": "sac-05708",
      "length": 1238,
      "ok": true,
      "work": 22966
    },
    {
      "certificate_hash": "sha256:725ac082ec4579c7686d526f05a4e1efdfc2a71398ab63788df3c3f0f3d2035f",
      "challenge_id": "sac-01324",
      "length": 1239,
      "ok": true,
      "work": 20477
    },
    {
      "certificate_hash": "sha256:df2f96579f3a1d367fe03041738ab8ebd3d76b1ad665b65614fe9adbfb40fc06",
      "challenge_id": "sac-00647",
      "length": 1241,
      "ok": true,
      "work": 20526
    },
    {
      "certificate_hash": "sha256:8f9168f75d8a55c21ba4e44e039779bda48922a5144411bfacf95c1f3fe34a26",
      "challenge_id": "sac-00463",
      "length": 1252,
      "ok": true,
      "work": 23384
    },
    {
      "certificate_hash": "sha256:93348592580ca93b1d5ffc426d505215b28851364c155343efbde35480fc4ce9",
      "challenge_id": "sac-08148",
      "length": 1261,
      "ok": true,
      "work": 23656
    },
    {
      "certificate_hash": "sha256:314687b0aa0a709fc3796d20ed7ad9c49e20251fcf64a5d5dcfc441735cec46d",
      "challenge_id": "sac-06988",
      "length": 1265,
      "ok": true,
      "work": 22379
    },
    {
      "certificate_hash": "sha256:21b21d24dfec07d943f44d0438b0e3258a2f28c0b8c8a0ed62393742381058c9",
      "challenge_id": "sac-02772",
      "length": 1279,
      "ok": true,
      "work": 21688
    },
    {
      "certificate_hash": "sha256:eae87b5619e5613cd744aae44ddbaa1ce86d2a20a161eba2cf7d8695d902eb48",
      "challenge_id": "sac-05564",
      "length": 1279,
      "ok": true,
      "work": 25542
    },
    {
      "certificate_hash": "sha256:fbc799c899f74aaf7f8d90a1e46a2df58d84cbfbce266f63f37190d628d5b491",
      "challenge_id": "sac-03446",
      "length": 1283,
      "ok": true,
      "work": 21500
    },
    {
      "certificate_hash": "sha256:a81e7983bde4dab403397b8659589a7a3c9dcd6d182bc27d284fdad3c6a6c95f",
      "challenge_id": "sac-00322",
      "length": 1287,
      "ok": true,
      "work": 22317
    },
    {
      "certificate_hash": "sha256:91cc59c052132621f78a6fe69a708b8bba234107dab42a502bc41d5e86e41689",
      "challenge_id": "sac-07908",
      "length": 1290,
      "ok": true,
      "work": 25715
    },
    {
      "certificate_hash": "sha256:f1533b8057c93d5da969b822db9759bb5c156930cea883e5b8c89ee7850a7484",
      "challenge_id": "sac-01079",
      "length": 1292,
      "ok": true,
      "work": 28777
    },
    {
      "certificate_hash": "sha256:ea4bed3d517f79ffe22923efe2c0c1dfb3973af8e04d36c1629a5e088554fe37",
      "challenge_id": "sac-03418",
      "length": 1293,
      "ok": true,
      "work": 24441
    },
    {
      "certificate_hash": "sha256:929ffacd606c9af77122c20598ab8585a8920a3ae667f4083938d7cf65cd9786",
      "challenge_id": "sac-09158",
      "length": 1295,
      "ok": true,
      "work": 23501
    },
    {
      "certificate_hash": "sha256:5bbadfe08ab37ada4dd611063d2b6c8384ae391900e2ed2ec142efafeed57d27",
      "challenge_id": "sac-04865",
      "length": 1300,
      "ok": true,
      "work": 22856
    },
    {
      "certificate_hash": "sha256:9a6a3e79385e38d121c865c8f475b616b34701da4d31161d866f743923f3c1d7",
      "challenge_id": "sac-08647",
      "length": 1302,
      "ok": true,
      "work": 22288
    },
    {
      "certificate_hash": "sha256:4680add2d855b10b0fa1355302e0c4a33d18ef01dd74e3058e3192066d4ed66c",
      "challenge_id": "sac-03611",
      "length": 1304,
      "ok": true,
      "work": 21309
    },
    {
      "certificate_hash": "sha256:faa31cc390b70e74772b3550ebe508c4d8fdd4deb746e95f0687199c5a523a11",
      "challenge_id": "sac-03284",
      "length": 1306,
      "ok": true,
      "work": 25579
    },
    {
      "certificate_hash": "sha256:a5997d82235c1acd4190c1fa0e5d4342b2f47311d072edc0a9347d6a1c35363e",
      "challenge_id": "sac-03833",
      "length": 1315,
      "ok": true,
      "work": 34668
    },
    {
      "certificate_hash": "sha256:ef0f13916132dd84b3a776bd92ce67cf05e60dca7fd8b6a74a313cd056ce3fdb",
      "challenge_id": "sac-06005",
      "length": 1327,
      "ok": true,
      "work": 22753
    },
    {
      "certificate_hash": "sha256:ac9e3b555db6be863a7d6715cd6786c62b44655d6e745bfa2629ca2b63213497",
      "challenge_id": "sac-06372",
      "length": 1329,
      "ok": true,
      "work": 24296
    },
    {
      "certificate_hash": "sha256:d1da59db45600234c2a6e6f0ae82598bac32dd4e279b11c86843a4f20be38036",
      "challenge_id": "sac-03799",
      "length": 1331,
      "ok": true,
      "work": 24061
    },
    {
      "certificate_hash": "sha256:905e3048117407167c3e720dd92785377767264141f7bc068199d7581418afb2",
      "challenge_id": "sac-05598",
      "length": 1334,
      "ok": true,
      "work": 28884
    },
    {
      "certificate_hash": "sha256:7dd42f2dd2480b6510777306a5f3c87b31725989be5e5df4600efc7c94fd6ccc",
      "challenge_id": "sac-00174",
      "length": 1337,
      "ok": true,
      "work": 24510
    },
    {
      "certificate_hash": "sha256:5f18d437af880213f9ecacb515576afdf212caeaf5eebee08c585ad77bdcd93d",
      "challenge_id": "sac-07302",
      "length": 1338,
      "ok": true,
      "work": 25618
    },
    {
      "certificate_hash": "sha256:79aaacc2714bbd51496cc1fc3936ba8d8044000ef668e561b6289a0c10da6443",
      "challenge_id": "sac-03273",
      "length": 1340,
      "ok": true,
      "work": 23408
    },
    {
      "certificate_hash": "sha256:78a424d82ca74d1e0124368cbfab2cc8bb5425dfb52012bb22bf352d2c4853d9",
      "challenge_id": "sac-08652",
      "length": 1358,
      "ok": true,
      "work": 22416
    },
    {
      "certificate_hash": "sha256:4c6996aee7d37e384e424fb1f6645ce0794eb8806331be56ea163a63975cf4b6",
      "challenge_id": "sac-00344",
      "length": 1360,
      "ok": true,
      "work": 23612
    },
    {
      "certificate_hash": "sha256:711cc61799884bcdf11bcb62e4b0fb96f2c0aaa728a67a11563c8becd2a1272e",
      "challenge_id": "sac-01224",
      "length": 1363,
      "ok": true,
      "work": 24820
    },
    {
      "certificate_hash": "sha256:1fe97bafdca88ef9fb319253daec00ffa1c8f6f5f503643e2fa77e124e728010",
      "challenge_id": "sac-04860",
      "length": 1368,
      "ok": true,
      "work": 29609
    },
    {
      "certificate_hash": "sha256:1697b22f25e5d2fe2d5126361abef9f3a051a1bab3dcf4dff6a0865e23d83e14",
      "challenge_id": "sac-06653",
      "length": 1368,
      "ok": true,
      "work": 25978
    },
    {
      "certificate_hash": "sha256:6051084f0ca95c2e6183a0e4dc5acab7c87df528287bc90f19ceba25e75aadcc",
      "challenge_id": "sac-07863",
      "length": 1373,
      "ok": true,
      "work": 24128
    },
    {
      "certificate_hash": "sha256:7021207a5d9db709c414a18025adb3ce26c98fc738e93f5bbaa195f185fc6dcd",
      "challenge_id": "sac-00836",
      "length": 1375,
      "ok": true,
      "work": 25793
    },
    {
      "certificate_hash": "sha256:6a53cbe8284502a1eb2311b06f3d2febb0ae617484d8429f65f014ca53895b4c",
      "challenge_id": "sac-07164",
      "length": 1376,
      "ok": true,
      "work": 24438
    },
    {
      "certificate_hash": "sha256:33efcb808f6cac34d70eb569d413d5422acb50ee8154147b8130291cb6a06138",
      "challenge_id": "sac-04817",
      "length": 1396,
      "ok": true,
      "work": 26115
    },
    {
      "certificate_hash": "sha256:570e791cc2e1555c0c8fd6b0028386b0d3a7f14ba8d58efaf5fb21da445b135f",
      "challenge_id": "sac-07189",
      "length": 1397,
      "ok": true,
      "work": 26023
    },
    {
      "certificate_hash": "sha256:88dfe0735b1dcec59f9b5edfab4b35d8270ef3a743ee8c691920b5a9f51febd2",
      "challenge_id": "sac-04053",
      "length": 1401,
      "ok": true,
      "work": 29365
    },
    {
      "certificate_hash": "sha256:092d8fac48a65769e52c5c75ad7da61844980b3e530fe903d2bc6e93488e96fc",
      "challenge_id": "sac-04789",
      "length": 1403,
      "ok": true,
      "work": 24980
    },
    {
      "certificate_hash": "sha256:2bffa2ff345e7ee2ab036011d6444b0b84f5b00b06c63fce43b11dfe136db0a0",
      "challenge_id": "sac-09112",
      "length": 1404,
      "ok": true,
      "work": 25913
    },
    {
      "certificate_hash": "sha256:d22be30f12ff0a6ac20eb2cc08c09d509f7b42355c224746f3fb904dc99758e3",
      "challenge_id": "sac-01260",
      "length": 1412,
      "ok": true,
      "work": 22869
    },
    {
      "certificate_hash": "sha256:71669a9bec60224b1b46e24014689fc47b324c7ca457e5c199903ecc2efb4b28",
      "challenge_id": "sac-08460",
      "length": 1416,
      "ok": true,
      "work": 36091
    },
    {
      "certificate_hash": "sha256:0e2f7e718a63df6858150edf3e1fc90ebb58d3f9be96f0a020c51dcb33ce7748",
      "challenge_id": "sac-05561",
      "length": 1417,
      "ok": true,
      "work": 26173
    },
    {
      "certificate_hash": "sha256:d073e2a6bf7027f27e0033d0017ad628cc6910dbf1fc1252a764f23cd086c501",
      "challenge_id": "sac-08178",
      "length": 1417,
      "ok": true,
      "work": 24625
    },
    {
      "certificate_hash": "sha256:0dd66bded30b4efc733d4f656c15f20c89cb5d4511e260bd6b8ae22fee9d6bc9",
      "challenge_id": "sac-00279",
      "length": 1421,
      "ok": true,
      "work": 26602
    },
    {
      "certificate_hash": "sha256:7f4333829747e5239bf94dd2c08325091c46dd13a71277ad3848749ad3e3fe7a",
      "challenge_id": "sac-00496",
      "length": 1426,
      "ok": true,
      "work": 26562
    },
    {
      "certificate_hash": "sha256:95f18c2cfa68e54b1fa696f3cc444ec503423095dfb41466e8dc373d13efc363",
      "challenge_id": "sac-08215",
      "length": 1432,
      "ok": true,
      "work": 25577
    },
    {
      "certificate_hash": "sha256:57a0b44d7da3bd3116e69f2337df22f475203b0916338a4e34e20a46f1881913",
      "challenge_id": "sac-03769",
      "length": 1436,
      "ok": true,
      "work": 24383
    },
    {
      "certificate_hash": "sha256:adebbe00f2da271a55644ba2569223d3cb67cdec1d53f99d4ade359c1e665527",
      "challenge_id": "sac-05958",
      "length": 1450,
      "ok": true,
      "work": 25482
    },
    {
      "certificate_hash": "sha256:6b445897a73e5123cd9eef0ec71622cb27cbd1e4d3775985af9f6600a5efda70",
      "challenge_id": "sac-04088",
      "length": 1453,
      "ok": true,
      "work": 27041
    },
    {
      "certificate_hash": "sha256:637ab2080db01cd6bfef460988ba9527f3ea6e0c1467557b70b70146dc8da873",
      "challenge_id": "sac-06501",
      "length": 1453,
      "ok": true,
      "work": 27048
    },
    {
      "certificate_hash": "sha256:7694426cc4736cde5dde0b547e73bb6e3505dea0d504681c3a48ee60a92b0e74",
      "challenge_id": "sac-06717",
      "length": 1453,
      "ok": true,
      "work": 29345
    },
    {
      "certificate_hash": "sha256:7456def63f8e0a565845efd1d303597efd47034294b23daaf69f494075042fa1",
      "challenge_id": "sac-07790",
      "length": 1458,
      "ok": true,
      "work": 27751
    },
    {
      "certificate_hash": "sha256:956d6c09de1164de1527565ce26c46fd1651de2c825e9381b8636419787a9c41",
      "challenge_id": "sac-06720",
      "length": 1462,
      "ok": true,
      "work": 26827
    },
    {
      "certificate_hash": "sha256:94ffd82b980ab9f187c034629ac3016b7ce0712f25d19c8f70154577c624a8bb",
      "challenge_id": "sac-06217",
      "length": 1464,
      "ok": true,
      "work": 24517
    },
    {
      "certificate_hash": "sha256:b2cf96d4a00dc18f38fb021c1b652b22d802677b03423052681b25df3ea8a499",
      "challenge_id": "sac-06978",
      "length": 1467,
      "ok": true,
      "work": 26419
    },
    {
      "certificate_hash": "sha256:4c84f9fe81b9c40eb22e6df2bda7005f04ae59a5f80fad6e8c2cf02b88b17e88",
      "challenge_id": "sac-00204",
      "length": 1470,
      "ok": true,
      "work": 36695
    },
    {
      "certificate_hash": "sha256:0cce1c107c35edd583d36e300a17c8ccbcdc1732de9e7b3819eb6ad651268520",
      "challenge_id": "sac-09023",
      "length": 1470,
      "ok": true,
      "work": 24039
    },
    {
      "certificate_hash": "sha256:7e5307a9ce9449185fbf7466a82f5fe5bed1c4559adfb578887ac8a8ca5d17ba",
      "challenge_id": "sac-04965",
      "length": 1482,
      "ok": true,
      "work": 24925
    },
    {
      "certificate_hash": "sha256:9cc0813e3ebb886d7923062e7fd88336a14635cfac7b308499fd35be58870eba",
      "challenge_id": "sac-05465",
      "length": 1482,
      "ok": true,
      "work": 28946
    },
    {
      "certificate_hash": "sha256:7b4a49c0cb18f587c4440735a912c4680f628dfcce625aaa5c6a82d920e3db8c",
      "challenge_id": "sac-00382",
      "length": 1483,
      "ok": true,
      "work": 26749
    },
    {
      "certificate_hash": "sha256:cb4637c1eb04dfbde0ad349c36e9645d63e2af3be2a9c2d295cb0e8d343ed9da",
      "challenge_id": "sac-06446",
      "length": 1483,
      "ok": true,
      "work": 25198
    },
    {
      "certificate_hash": "sha256:7dc2b84c80f3d5c5d5d3fd6d1ac9854686c75a8114375093a518b404b3b2c0b8",
      "challenge_id": "sac-03051",
      "length": 1486,
      "ok": true,
      "work": 29027
    },
    {
      "certificate_hash": "sha256:bce4cfc895d16b46a5f711f47e894472df4c18e25891923955d0f503dca1bc2d",
      "challenge_id": "sac-04957",
      "length": 1486,
      "ok": true,
      "work": 31292
    },
    {
      "certificate_hash": "sha256:f7f4e6b74028a42f6923e9a3bcf0d91f51ea0fd0043b270c26170928a7cd71fb",
      "challenge_id": "sac-05820",
      "length": 1486,
      "ok": true,
      "work": 30099
    },
    {
      "certificate_hash": "sha256:9e5e375905b7d89e8334c706c75fe81327f330b58d5faa14c9a4a191c319c7f3",
      "challenge_id": "sac-05380",
      "length": 1493,
      "ok": true,
      "work": 27444
    },
    {
      "certificate_hash": "sha256:cb8504f75ee755b5b2c44259eaa224d4189e797bf685851a921482c98821751f",
      "challenge_id": "sac-05459",
      "length": 1497,
      "ok": true,
      "work": 25613
    },
    {
      "certificate_hash": "sha256:28781559934f2f663f867f29a76d4853c9d899d7e682fb943aaa607d8a25ec95",
      "challenge_id": "sac-06957",
      "length": 1498,
      "ok": true,
      "work": 26283
    },
    {
      "certificate_hash": "sha256:8e747710854c36eb1549e836ae4fb8054e460c6ef3dd965cd6b9c2b690db1de5",
      "challenge_id": "sac-08220",
      "length": 1499,
      "ok": true,
      "work": 27702
    },
    {
      "certificate_hash": "sha256:46709fc6f4e2e797da0dbe5d811586361878c9715ef62c701708141f6b858f22",
      "challenge_id": "sac-01057",
      "length": 1500,
      "ok": true,
      "work": 26678
    }
  ]
}
```


All part files passed: yes
