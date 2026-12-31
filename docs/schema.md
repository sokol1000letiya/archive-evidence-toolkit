# Evidence schema 1.1

Required fields are `source_id`, `operation_id`, and `source_pdf`. A source locator may use the form `file.pdf#page=12`; optional image coordinates use `file.pdf#page=12&x=10&y=20&w=100&h=80`. The separate `image_bbox` field can store the same four coordinates as `x,y,width,height`.

The `record_layer` field separates the literal source (`source`), the normalized historical operation (`operation`), and a later aggregation (`summary`). The `review_status`, `confidence`, `reviewed_by`, and `reviewed_at` fields record the human review state. `duplicate_of` can point to a canonical operation without deleting a repeated source record.
