# Taxonomy {: #taxonomy_concept}

Many organisations sort their offering by disciplines, topics or competences: courses in the catalog, questions in the question bank, media in the Media Center. Without a shared order, every area keeps its own keywords, and the same thing has a different name in every place. A taxonomy defines this order once, centrally. System administrators then decide in the system administration for each area which taxonomy applies there.

This page explains how a taxonomy is structured. Four pages describe how you use it:

| Topic | What for |
|---|---|
| [Areas](Taxonomy_Areas.md) | Select which taxonomy applies in which area of OpenOlat. |
| [Subjects](Taxonomy_Subjects.md) | Assign courses, questions, media and events to a subject and filter lists by it. |
| [Catalog](Taxonomy_Catalog.md) | Structure the catalog by discipline. |
| [Competences](Taxonomy_Competences.md) | Record who teaches, manages or masters a discipline. |


## What is a taxonomy? {: #what_is_a_taxonomy}

A taxonomy orders terms in several steps into a tree: general terms are at the top, more specific ones on each step below. The principle is familiar from biology, which orders living things this way. The lion belongs to the big cats, the big cats belong to the carnivores, the carnivores to the mammals. Under the big cats, the lion stands next to other species, for example the tiger. Each term therefore has at most one superordinate term, but several more specific terms can be placed below it.

In OpenOlat, a taxonomy uses the same principle to order the disciplines, topics or competences of your organisation. A taxonomy by discipline can look like this, for example:

- Languages
    - German
    - English
- STEM
    - Mathematics
    - Biology

STEM stands for science, technology, engineering and mathematics. This page and the four topic pages use this example.

With these terms you classify learning resources, implementations, questions and media, and describe what people can do or teach. The taxonomy in OpenOlat only shares its name with Bloom's taxonomy of learning objectives: it orders terms in a tree and does not grade learning objectives.

OpenOlat manages any number of taxonomies side by side, for example one by discipline for the catalog and one by competence for the ePortfolio.

[To the top of the page ^](#taxonomy_concept)


## Structure of a taxonomy [:octicons-tag-16:{ title="from Release 12.2 (OO-3047)" }](https://track.frentix.com/issue/OO-3047){:target="_blank"} {: #structure}

Anyone who sets up a taxonomy or uses it in an area comes across four terms that build on each other:

| Term | What it is | Example |
|---|---|---|
| Taxonomy | the whole tree, with title and reference | «Disciplines» |
| Taxonomy level | a single term in the tree, with title, description and optional images | «Languages», below it «English» |
| Level type | the kind of a taxonomy level. It defines whether levels of this type appear in the document pool, can be selected as a competence in the ePortfolio and group evidence of achievement | «Field of action» (a group of related disciplines), «Discipline» |
| Competence | the link between a person and a taxonomy level, with one of four competence types, see [Taxonomy: Competences](Taxonomy_Competences.md) | a person teaches «English» |

Despite its name, a taxonomy level is not a step of the tree, but a single term in it. «Languages» and «STEM» are two taxonomy levels on the same step. «German» and «English» are placed under «Languages» and are therefore called sublevels of «Languages».

!!! info "Important"

    If a taxonomy level is attached to a learning resource, an implementation, a question or a media item, it is called a subject there. A subject is therefore not a separate structure, but a taxonomy level on an object.

![System administrators create taxonomy levels, authors select them on the object as a subject](../assets/taxonomy_concept_subject_flow_v2_en.svg){ class="shadow lightbox" title="From creating the taxonomy level to the subject · 2026.11.05" }

[To the top of the page ^](#taxonomy_concept)


## Subject and competence {: #how_it_works}

Anyone who maintains a taxonomy once uses each of its taxonomy levels in two places: on objects and on people.

- **On objects** it is called a subject. Authors assign courses, questions and media to subjects, course planners the implementations. Through the subjects, people find offers in the catalog, narrow down lists with filters and evaluate results.
- **On people** it is called a competence. A competence shows whether a person aims for, masters, teaches or manages a discipline. The Teach and Manage competences open the access to the subjects in the question bank. In the document pool, competences open the access to the documents of a taxonomy level, depending on the setting of the level type.

In which areas a taxonomy is available for selection is defined by system administrators per area, see [Taxonomy: Areas](Taxonomy_Areas.md). Regardless of this, a person sees their competences in the user tools under "Competences", from all taxonomies.

![A taxonomy level serves on objects as a subject and on people as a competence](../assets/taxonomy_concept_how_it_works_v3_en.svg){ class="shadow lightbox" title="Subject and competence · 2026.12.23" }

[To the top of the page ^](#taxonomy_concept)


## Further information {: #further_information}

**Further reading**<br>
[Taxonomy: Areas >](Taxonomy_Areas.md)<br>
[Taxonomy: Subjects >](Taxonomy_Subjects.md)<br>
[Taxonomy: Catalog >](Taxonomy_Catalog.md)<br>
[Taxonomy: Competences >](Taxonomy_Competences.md)<br>
[Module Taxonomy >](../../../manual_admin/administration/Modules_Taxonomy.md)

[To the top of the page ^](#taxonomy_concept)
