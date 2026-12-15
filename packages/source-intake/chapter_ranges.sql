-- Historic chapters used start times only. Derive ends from the current
-- chapter sequence without rewriting original WorkRecords or revision hashes.
create or replace view source_intake.asset_chapter_range with (security_invoker = true) as
select asset_id, ordinal, start_seconds,
       case when boundary > start_seconds then boundary end as end_seconds,
       title, description
from (
    select c.*, lead(c.start_seconds, 1, a.duration_seconds) over
        (partition by c.asset_id order by c.ordinal) as boundary
    from source_intake.asset_chapter c
    join source_intake.asset a on a.id = c.asset_id
) ranges;

