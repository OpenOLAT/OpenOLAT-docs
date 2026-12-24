# Quality Management: Analysis {: #Quality_Management_Analysis}


## Reports and analyses [:octicons-tag-16:{ title="from Release 13.0 (OO-3687)" }](https://track.frentix.com/issue/OO-3687) {: #reports_analysis}

A [data collection](Quality_Management_Data_Collections.md) can, for example, be carried out across several courses.
There is a report for each data collection.

![A data collection links one form to courses, coaches and curricula and delivers a report for the survey period](assets/quality_management_case2_v1_de.png){ class="lightbox" title="Data collection in the module Quality management" }

The analysis tool can perform an evaluation **across several data collections/reports**.

![Two data collections with the same form each deliver a report, the analysis tool combines both into one analysis](assets/quality_management_analysis_v2_de.png){ class="lightbox" title="From the form to the analysis" }

!!! info "Important"

    Reports are always compiled and displayed from the data currently available in the database when they are called up. This means that no document is created, but the current status is displayed. (If a document is required, it would have to be created via an export.)

    An analysis is, so to speak, a collective report that is created by combining several report queries.

[To the top of the page ^](#Quality_Management_Analysis)

---


## Open analysis {: #open_analysis}

To view analyses of the quality management, click on the link **"Go to analysis tool"** in the section Analysis.

![Section Analysis with the link Go to analysis tool and entry Quality management in the More menu highlighted](assets/quality_management_analysis_menu1_v1_de.png){ class="shadow lightbox" title="Start page of the quality management" }

Then select your analysis and click on **"Open"** there.

![Card of a saved analysis with creation date, first and last data collection, number of data collections and participations and the link Open](assets/quality_management_analysis_menu2_v1_de.png){ class="shadow lightbox" title="Section Analysis in the quality management" }


An analysis can only be created from data collections/reports that are based on the same form (to ensure comparability). If different forms are used, a separate analysis is required for each form.

[To the top of the page ^](#Quality_Management_Analysis)

---


## Analyzing data collections {: #analyzing_data_collections}

As soon as you open the analysis tool, OpenOlat compiles the analysis from the current data.

The analysis tool evaluates the data from various [data collections](Quality_Management_Data_Collections.md). It is the same data that the report of a single data collection uses.

Quality managers and administrators have access to the reports at all times, even while a data collection is still running and further survey results may be received.
In analyses, which correspond to a "collective report" from several data collections, on the other hand, only finished data collections are displayed.

[To the top of the page ^](#Quality_Management_Analysis)

---


## Data sources {: #data_source}

The following rules apply to the data basis of an analysis:

* For analyses, only data from already finished [data collections](Quality_Management_Data_Collections.md) is taken into account. (A data collection finishes itself at the end of the defined time window.)

* For both data collections and analyses, only data originating from the organisation of the quality manager is taken into account.

* Filters can be used to make a selection. The data collections defined in the filter are then taken into account as the data source for analyses. If there is no restriction by a filter, OpenOlat takes into account all data collections carried out with the form of this analysis.

![Filter area with data collections from and to, topic, organisation and role of the participants, opened via the button Filter at the top right](assets/quality_management_analysis_filter_v1_de.png){ class="shadow lightbox" title="Tab Overview of an analysis" }

[To the top of the page ^](#Quality_Management_Analysis)

---


## Who has access to analyses? {: #access}

Quality managers, administrators and principals access analyses. Principals only view the analyses. A view captures the selected filters and settings of an analysis. Quality managers and administrators save and delete views ("Save view", "Delete view").

You can access the analyses via the main navigation under:<br>
`Quality management > Analysis`

If organisations are used, the following applies: <br>
For both data collections and analyses, quality managers only see the data of the organisations for which they have the role.

[To the top of the page ^](#Quality_Management_Analysis)

---


## The color code in analyses {: #color_code}

**Which color codes are there?**<br>
Within the quality management, 3 colors are used for 3 categories:

* green = Good
* yellow = Neutral
* red = Insufficient


**Where can these color codes be found?**<br>
The rating is used in the individual reports and in the analysis, e.g. in the heat map.
In addition, the criteria of some data collection generators are based on these range divisions.


**Setting: When does which color code appear?**<br>
The 3 categories "Good", "Neutral" and "Insufficient" are defined and delimited from each other in the rubric element:

Proceed as follows:

- Select and open the form in the authoring area
- Edit the form: `Form > Administration > Form editor`
- Select the rubric element
- Open the inspector pop-up (click on the gear icon at the top left of the selection frame)
- Select the tab "Extended" in the inspector
- Enter the values for "Insufficient", "Neutral" and "Good" there.

![Tab Extended in the inspector of the rubric with the value ranges Insufficient, Neutral and Good highlighted, plus the gear icon of the rubric element](assets/quality_management_analysis_colorcode_definition_v1_de.png){ class="lightbox" title="Rubric element in the form editor" }

[To the top of the page ^](#Quality_Management_Analysis)

---


## Analysis: Tab Overview {: #tab_overview}

The first 4 tabs (Overview, Tables, Diagrams, Individual forms) show the same as the segments of the same name in the [report of a data collection](Quality_Management_Data_Collections.md#tab_report). The analysis, however, evaluates several data collections together.

The tab "Overview" starts with the "Figures", for example the return rate. Below them, there is a diagram for each rubric:

* Each bar shows the average of one question across all data collections.
* The bar T shows the average of all questions of the rubric.
* What the colors of the bars mean is described under [The color code in analyses](#color_code).

At the bottom, the diagram "Duration" shows how long the participants needed for the form.

![Key figures with number of data collections and response rate, bar chart Total rubrics with red and green colored bars per question and the bar T](assets/quality_management_analysis_overview_v1_de.png){ class="shadow lightbox" title="Tab Overview of an analysis" }

[To the top of the page ^](#Quality_Management_Analysis)

---



## Analysis: Tab Tables {: #tab_table}

In the tabular display, all answers of all elements of the form are listed in detail.

![Table with the answers per question in the columns 1 to 6, count, median, variance, standard deviation and color-coded average](assets/quality_management_analysis_tables_v1_de.png){ class="shadow lightbox" title="Tab Tables of an analysis" }

[To the top of the page ^](#Quality_Management_Analysis)

---


## Analysis: Tab Diagrams {: #tab_diagram}

The diagrams are based on the same data as the tabular display.

![Bar chart of the answer distribution per question with the key figures number of answers, median, variance, standard deviation and average](assets/quality_management_analysis_graphs_v1_de.png){ class="shadow lightbox" title="Tab Diagrams of an analysis" }

[To the top of the page ^](#Quality_Management_Analysis)

---


## Analysis: Tab Individual forms {: #tab_forms}

For insight into the data basis, the forms of the individual participants can also be viewed.

![List of participants with first name and last name and an eye icon to open the single form](assets/quality_management_analysis_single_form_v1_de.png){ class="shadow lightbox" title="Tab Individual forms of an analysis" }

[To the top of the page ^](#Quality_Management_Analysis)

---


## Analysis: Tab Heat map {: #tab_heatmap}

In the heat map, the problematic areas are visualized and become apparent more quickly.
The data can be grouped and filtered there according to various criteria.

The use of the colors and their assignment to a certain quality range (good, neutral, insufficient) is defined in the rubric element of the form.

The size of the dots symbolizes the number of answers.

These tools enable comparisons.

![Heat map with three groupings and the option Only insufficient, per data collection colored dots for the questions F1 to F7, the average and Trend detail](assets/quality_management_analysis_heatmap_filter_v1_de.png){ class="shadow lightbox" title="Tab Heat map of an analysis" }

[To the top of the page ^](#Quality_Management_Analysis)

---


## Analysis: Tab Trend [:octicons-tag-16:{ title="from Release 13.2 (OO-3777)" }](https://track.frentix.com/issue/OO-3777) {: #tab_trend}

In the **heat map** you can see whether an **overall rating** is good or bad over the entire period.

In the **trend**, on the other hand, you can see whether a topic has been rated differently **over time**.

If actions have been taken, the trend shows whether and from when the actions have had an effect.

![Trend with grouping by topic Course, temporal grouping Year and average values 2019 to 2023 with arrow symbols for the development](assets/quality_management_analysis_trend3_v1_de.png){ class="shadow lightbox" title="Tab Trend of an analysis" }

[To the top of the page ^](#Quality_Management_Analysis)

---


## Print and export analyses {: #print_export}

Several buttons are available at the top right for exporting (pdf, Excel) and printing the created analyses.

![Buttons Export Excel, Export PDF and Print at the top right highlighted](assets/quality_management_analysis_export_v1_de.png){ class="shadow lightbox" title="Tab Overview of an analysis" }


[To the top of the page ^](#Quality_Management_Analysis)

---


## Analysis for organisations {: #analysis_for_org_units}

An analysis for a specific organisation requires the module "Organisations". System administrators switch it on in the system administration:<br>
`Administration > Modules > Organisations`

The role Quality manager can then be assigned for individual organisations. Quality managers then only access the data of the organisations for which they have the role. The page [Roles and Rights](../basic_concepts/Roles/index.md#orgunit) describes how you limit a role to an organisation.

If quality managers have access to several or all organisations, they restrict the survey to the desired organisations when creating a data collection. To do this, they select the organisations in the field "Organisations" in the tab "Configuration" of the data collection.

![Drop-down Organisations with OpenOLAT and three subordinate organisations highlighted](assets/quality_management_analysis_orgunit_v1_de.png){ class="shadow lightbox" title="Tab Configuration of a data collection" }


[To the top of the page ^](#Quality_Management_Analysis)

---


## Further information {: #further_information}

[Quality Management: Data collections >](Quality_Management_Data_Collections.md)<br>
[The form editor >](../learningresources/Form_Editor/index.md)<br>
[Quality Management: Overview >](Quality_Management/index.md)<br>
[The form element rubric >](../learningresources/Form_Element_Rubric.md)<br>
[Quality Management: Data Collection Generators >](Quality_Management_Data_Collection_Generators.md)<br>
[Roles and Rights: Which roles are available? >](../basic_concepts/Roles/index.md)

[To the top of the page ^](#Quality_Management_Analysis)
