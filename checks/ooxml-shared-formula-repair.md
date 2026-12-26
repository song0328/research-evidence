# Exact minimum stored formula texts for overlapping OOXML shared groups

## Result
Actual Apache POI regression fixtures require exactly 20 and 3 texts instead of 72 and 9 explicit members under a fixed membership-preserving split contract.

## Primary and related sources
- https://github.com/apache/poi/tree/668a641caf900fb1ffc5d435a74beef78e9d216e/test-data/spreadsheet
- https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.spreadsheet.cellformula?view=openxml-2.9.1
- https://github.com/apache/poi/pull/1332

## Scope and limits
Original membership and templates known, limited same-sheet A1 grammar; no merging across original groups. Native openpyxl readback, Excel/LibreOffice recalc not run; not a new bug, arbitrary repair, byte-optimum or runtime claim. Historical priority is not asserted; not peer reviewed.

## Proof and reproducible evidence
Actual shared-group membership means t=shared and same si, not every cell of declared ref bounding rectangle. Source spec disallows overlapping shared master rectangles; holes can be explicit overrides. For supported relative A1 refs, reanchor a→b→c equals a→c where coordinates valid; relative row/col displacements add, absolute stay fixed. Compare expanded formulas with whitespace normalization outside quoted strings. If original master missing, cached values cannot uniquely determine formula: nested fixture values1 and blank B cells match both 2−1 and 1+B1, diverge under later B1=1; abstain.
Fix each original group's membership and exact translation template, no cross-group merges. Objective number of persisted texts (one shared master or explicit singleton). A legal plan consists of disjoint master rectangles within one sheet; nonmembers and explicit overrides preserved. WLOG any selected rectangle includes all original SAME-group members inside: omitted such member cannot belong to another shared rectangle because overlap forbidden, hence explicit singleton that can be absorbed without worsening objective. Shrink to tight bbox; no new overlap. Therefore enumerate every tight axis-aligned rectangle induced by at least two members of one group, with saving |members|−1 from all-explicit. Select maximum weight disjoint boxes; remaining members stay explicit, exact equivalence. Integer DP by earliest grid position occupancy bitmask: take/skip any candidate beginning there and reject occupied intersections; or row-sweep end-row per column. Both complete and finite, MILP with per-grid-cell occupancy agrees. Candidate group0 complex selected rectangles and all groups coordinates in numeric receipt; source actual input follows pinned Apache POI tests, raw workbooks not redistributed. Complex RangeSetBlankBug 13 groups/72 members, 302 tight boxes, width4, author DP8664 and independent37065 states, exact optimum20=15 shared+5 explicit, whole-group only37. Nested SetBlank two groups/9 members,18 boxes,39 states exact3 shared texts (vs4 whole-group only). Other control workbooks membership40/4 exact1/3. All selected boxes contain actual top-left master, broad lower model even permits other anchors so tight under conservative guard. Candidate ZIP in memory only, 81 target expanded formulas preserved with native openpyxl, all other ZIP parts uncompressed bytes equal; nonformula/non-target XML compared semantically, namespace serialization allowed. No cache recomputation or overwrite. Source pin regression method testSetBlankOnNestedSharedFormulas documents original issue, not new defect.

## Independent verification
Root independent bitmask/rectangle generation all four fixtures ALL_PASS, actual 72+9 target members native load and unchanged other ZIP parts, five tamper cases rejected. Source public pinned TestXSSFSheet.java re-read matching blob4fce70c7abd0ced65ae82384e2f9d5b12a222ab0. Independent exact candidate hashes match receipts: complex cd43c8d8037fe6d7b896204fe28ab5692757a4d05acb4c0ab5a5233c9d018fbe, nested f1de236dec3aec3a8c4f7117470fc50ff6071eaa9 (use complete value in numeric source receipt, not this shorthand).

## Exact numeric certificate
```json
{
  "source_commit": "668a641caf900fb1ffc5d435a74beef78e9d216e",
  "members_and_boxes": [
    {
      "name": "shared_formulas.xlsx",
      "sheets": [
        {
          "name": "Label",
          "groups": [
            {
              "id": "0",
              "master": "A2",
              "ref": "A2:A41",
              "members": [
                "A2",
                "A3",
                "A4",
                "A5",
                "A6",
                "A7",
                "A8",
                "A9",
                "A10",
                "A11",
                "A12",
                "A13",
                "A14",
                "A15",
                "A16",
                "A17",
                "A18",
                "A19",
                "A20",
                "A21",
                "A22",
                "A23",
                "A24",
                "A25",
                "A26",
                "A27",
                "A28",
                "A29",
                "A30",
                "A31",
                "A32",
                "A33",
                "A34",
                "A35",
                "A36",
                "A37",
                "A38",
                "A39",
                "A40",
                "A41"
              ]
            }
          ],
          "plan": {
            "minimum": 1,
            "selected": [
              {
                "group": "0",
                "box": [
                  2,
                  1,
                  41,
                  1
                ],
                "members": [
                  "A2",
                  "A3",
                  "A4",
                  "A5",
                  "A6",
                  "A7",
                  "A8",
                  "A9",
                  "A10",
                  "A11",
                  "A12",
                  "A13",
                  "A14",
                  "A15",
                  "A16",
                  "A17",
                  "A18",
                  "A19",
                  "A20",
                  "A21",
                  "A22",
                  "A23",
                  "A24",
                  "A25",
                  "A26",
                  "A27",
                  "A28",
                  "A29",
                  "A30",
                  "A31",
                  "A32",
                  "A33",
                  "A34",
                  "A35",
                  "A36",
                  "A37",
                  "A38",
                  "A39",
                  "A40",
                  "A41"
                ]
              }
            ],
            "singles": []
          }
        }
      ]
    },
    {
      "name": "testSharedFormulasRangeSetBlankBug.xlsx",
      "sheets": [
        {
          "name": "Sheet1",
          "groups": [
            {
              "id": "0",
              "master": "H2",
              "ref": "H2:J17",
              "members": [
                "H2",
                "I2",
                "J2",
                "H3",
                "I3",
                "J3",
                "H4",
                "H5",
                "H8",
                "I8",
                "H9",
                "I9",
                "H10",
                "I10",
                "H11",
                "I11",
                "H12",
                "I12",
                "H16",
                "I16",
                "H17",
                "I17"
              ]
            },
            {
              "id": "1",
              "master": "G3",
              "ref": "G3:G10",
              "members": [
                "G3",
                "G4",
                "G5",
                "G6",
                "G7",
                "G8",
                "G9",
                "G10"
              ]
            },
            {
              "id": "2",
              "master": "I4",
              "ref": "I4:I5",
              "members": [
                "I4",
                "I5"
              ]
            },
            {
              "id": "3",
              "master": "J4",
              "ref": "J4:J5",
              "members": [
                "J4",
                "J5"
              ]
            },
            {
              "id": "4",
              "master": "I6",
              "ref": "I6:J7",
              "members": [
                "I6",
                "J6",
                "I7",
                "J7"
              ]
            },
            {
              "id": "5",
              "master": "J9",
              "ref": "J9:J10",
              "members": [
                "J9",
                "J10"
              ]
            },
            {
              "id": "6",
              "master": "J11",
              "ref": "J11:J21",
              "members": [
                "J11",
                "J12",
                "J16",
                "J17",
                "J18",
                "J19",
                "J20",
                "J21"
              ]
            },
            {
              "id": "7",
              "master": "G12",
              "ref": "G12:G21",
              "members": [
                "G12",
                "G16",
                "G17",
                "G18",
                "G21"
              ]
            },
            {
              "id": "8",
              "master": "H13",
              "ref": "H13:J15",
              "members": [
                "H13",
                "I13",
                "J13",
                "H14",
                "I14",
                "J14",
                "H15",
                "I15",
                "J15"
              ]
            },
            {
              "id": "9",
              "master": "G14",
              "ref": "G14:G15",
              "members": [
                "G14",
                "G15"
              ]
            },
            {
              "id": "10",
              "master": "H18",
              "ref": "H18:H21",
              "members": [
                "H18",
                "H21"
              ]
            },
            {
              "id": "11",
              "master": "I18",
              "ref": "I18:I21",
              "members": [
                "I18",
                "I21"
              ]
            },
            {
              "id": "12",
              "master": "H19",
              "ref": "H19:I20",
              "members": [
                "H19",
                "I19",
                "H20",
                "I20"
              ]
            }
          ],
          "plan": {
            "minimum": 20,
            "selected": [
              {
                "group": "0",
                "box": [
                  2,
                  8,
                  3,
                  10
                ],
                "members": [
                  "H2",
                  "I2",
                  "J2",
                  "H3",
                  "I3",
                  "J3"
                ]
              },
              {
                "group": "1",
                "box": [
                  3,
                  7,
                  10,
                  7
                ],
                "members": [
                  "G3",
                  "G4",
                  "G5",
                  "G6",
                  "G7",
                  "G8",
                  "G9",
                  "G10"
                ]
              },
              {
                "group": "0",
                "box": [
                  4,
                  8,
                  5,
                  8
                ],
                "members": [
                  "H4",
                  "H5"
                ]
              },
              {
                "group": "2",
                "box": [
                  4,
                  9,
                  5,
                  9
                ],
                "members": [
                  "I4",
                  "I5"
                ]
              },
              {
                "group": "3",
                "box": [
                  4,
                  10,
                  5,
                  10
                ],
                "members": [
                  "J4",
                  "J5"
                ]
              },
              {
                "group": "4",
                "box": [
                  6,
                  9,
                  7,
                  10
                ],
                "members": [
                  "I6",
                  "J6",
                  "I7",
                  "J7"
                ]
              },
              {
                "group": "0",
                "box": [
                  8,
                  8,
                  12,
                  9
                ],
                "members": [
                  "H8",
                  "I8",
                  "H9",
                  "I9",
                  "H10",
                  "I10",
                  "H11",
                  "I11",
                  "H12",
                  "I12"
                ]
              },
              {
                "group": "5",
                "box": [
                  9,
                  10,
                  10,
                  10
                ],
                "members": [
                  "J9",
                  "J10"
                ]
              },
              {
                "group": "6",
                "box": [
                  11,
                  10,
                  12,
                  10
                ],
                "members": [
                  "J11",
                  "J12"
                ]
              },
              {
                "group": "8",
                "box": [
                  13,
                  8,
                  15,
                  10
                ],
                "members": [
                  "H13",
                  "I13",
                  "J13",
                  "H14",
                  "I14",
                  "J14",
                  "H15",
                  "I15",
                  "J15"
                ]
              },
              {
                "group": "9",
                "box": [
                  14,
                  7,
                  15,
                  7
                ],
                "members": [
                  "G14",
                  "G15"
                ]
              },
              {
                "group": "7",
                "box": [
                  16,
                  7,
                  21,
                  7
                ],
                "members": [
                  "G16",
                  "G17",
                  "G18",
                  "G21"
                ]
              },
              {
                "group": "0",
                "box": [
                  16,
                  8,
                  17,
                  9
                ],
                "members": [
                  "H16",
                  "I16",
                  "H17",
                  "I17"
                ]
              },
              {
                "group": "6",
                "box": [
                  16,
                  10,
                  21,
                  10
                ],
                "members": [
                  "J16",
                  "J17",
                  "J18",
                  "J19",
                  "J20",
                  "J21"
                ]
              },
              {
                "group": "12",
                "box": [
                  19,
                  8,
                  20,
                  9
                ],
                "members": [
                  "H19",
                  "I19",
                  "H20",
                  "I20"
                ]
              }
            ],
            "singles": [
              {
                "group": "7",
                "coord": "G12"
              },
              {
                "group": "10",
                "coord": "H18"
              },
              {
                "group": "10",
                "coord": "H21"
              },
              {
                "group": "11",
                "coord": "I18"
              },
              {
                "group": "11",
                "coord": "I21"
              }
            ]
          }
        }
      ]
    },
    {
      "name": "testSharedFormulasSetBlank.xlsx",
      "sheets": [
        {
          "name": "Sheet1",
          "groups": [
            {
              "id": "0",
              "master": "A1",
              "ref": "A1:A10",
              "members": [
                "A1",
                "A2",
                "A4",
                "A5",
                "A9",
                "A10"
              ]
            },
            {
              "id": "1",
              "master": "A6",
              "ref": "A6:A8",
              "members": [
                "A6",
                "A7",
                "A8"
              ]
            }
          ],
          "plan": {
            "minimum": 3,
            "selected": [
              {
                "group": "0",
                "box": [
                  1,
                  1,
                  5,
                  1
                ],
                "members": [
                  "A1",
                  "A2",
                  "A4",
                  "A5"
                ]
              },
              {
                "group": "1",
                "box": [
                  6,
                  1,
                  8,
                  1
                ],
                "members": [
                  "A6",
                  "A7",
                  "A8"
                ]
              },
              {
                "group": "0",
                "box": [
                  9,
                  1,
                  10,
                  1
                ],
                "members": [
                  "A9",
                  "A10"
                ]
              }
            ],
            "singles": []
          }
        },
        {
          "name": "Sheet2",
          "groups": [],
          "plan": null
        },
        {
          "name": "Sheet3",
          "groups": [],
          "plan": null
        }
      ]
    },
    {
      "name": "TestShiftRowSharedFormula.xlsx",
      "sheets": [
        {
          "name": "Sheet1",
          "groups": [
            {
              "id": "0",
              "master": "D5",
              "ref": "D5:E5",
              "members": [
                "D5",
                "E5"
              ]
            },
            {
              "id": "1",
              "master": "D6",
              "ref": "D6",
              "members": [
                "D6"
              ]
            },
            {
              "id": "2",
              "master": "E6",
              "ref": "E6",
              "members": [
                "E6"
              ]
            }
          ],
          "plan": {
            "minimum": 3,
            "selected": [
              {
                "group": "0",
                "box": [
                  5,
                  4,
                  5,
                  5
                ],
                "members": [
                  "D5",
                  "E5"
                ]
              }
            ],
            "singles": [
              {
                "group": "1",
                "coord": "D6"
              },
              {
                "group": "2",
                "coord": "E6"
              }
            ]
          }
        }
      ]
    }
  ],
  "materialize": [
    {
      "name": "testSharedFormulasRangeSetBlankBug.xlsx",
      "input_sha256": "95c54e12bc9a7a80191fe1c9e2df866f029913d4b0cf8136fc0f5a65a63758c6",
      "candidate_sha256": "cd43c8d8037fe6d7b896204fe28ab5692757a4d05acb4c0ab5a5233c9d018fbe",
      "changed_parts": [
        "xl/worksheets/sheet1.xml"
      ],
      "formula_members_checked": 72,
      "other_zip_parts_byte_equal": true,
      "nonformula_and_nontarget_xml_semantically_equal": true,
      "native_formula_readback": "ALL_PASS",
      "native_excel_recalc": "NOT_RUN"
    },
    {
      "name": "testSharedFormulasSetBlank.xlsx",
      "input_sha256": "c32169723f04c099700eca384550728a547aea1e969ff0cd50ff6071eaa847c0",
      "candidate_sha256": "f1de236dec3aec3a8c4f7117470ff1a9a8f59d12e7af5373f374b25c9b416136",
      "changed_parts": [
        "xl/worksheets/sheet1.xml"
      ],
      "formula_members_checked": 9,
      "other_zip_parts_byte_equal": true,
      "nonformula_and_nontarget_xml_semantically_equal": true,
      "native_formula_readback": "ALL_PASS",
      "native_excel_recalc": "NOT_RUN"
    }
  ]
}
```
