create schema config;

create table config.value (
    id      int  not null,
    keyword text not null,
    value   text not null,
    primary key (id, keyword)
);

insert into config.value
(id, keyword, value)
values
 (0, 'calender-monthly-type', 'box')
,(0, 'calender-weekly-start', 'sunday')
;

