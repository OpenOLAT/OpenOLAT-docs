# External tools: AI module {: #ai}

!!! info "frentix customers"

    For frentix customers, their customer advisor at frentix takes care of the settings in the segments "AI providers", "AI features" and "AI processing pools". frentix supports the choice of provider and model, the API key and the operation of a self-hosted model.

In OpenOlat you are supported by AI at different points. For these points to work, you connect the AI providers you use in the AI module. The AI module supports multiple AI providers; you define per AI feature which provider and which model is used [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9253)" }](https://track.frentix.com/issue/OO-9253){:target="_blank"}.

The AI module is part of the external tools, see [External Tools: Overview >](External_Tools_-_Administration/index.md). It is located in the system administration, system administrators configure it there. Only the role system administrator opens the system administration, administrators do not reach it without this role either. How roles are granted is described in [Assign roles >](../usermanagement/Assign_roles.md).

## Configuration {: #config}

The AI module settings are located in the system administration under:<br>
`Administration > External tools > AI module`

The page has the title "Artificial intelligence". Above the view there are four buttons side by side, the segments. The active segment is highlighted, a click on another one switches the view below:

* **"AI providers"**: connect the AI services used and store an API key.
* **"AI features"**: define per feature whether AI is used and with which provider and model.
* **"AI processing pools"**: control how many AI calls are processed simultaneously.
* **"Usage log"**: review all AI calls on the instance with tokens and status.

![The segments AI providers, AI features, AI processing pools and Usage log highlighted, at the bottom right the button Add AI provider](assets/admin_external_tools_ai_tab_config_v3_en.png){ class="shadow lightbox" title="Segment AI providers of the AI module · 2026.12.07" }

[To the top of the page ^](#ai)

---

### AI providers {: #ai_provider}

In OpenOlat, the term "AI provider" refers to the service provider whose AI models are used for the various AI features on the platform.

Enable and configure the AI providers you want to use with the button "Add AI provider" on the right below the notes in the segment "AI providers".

As the operator of the platform you are obliged to inform your users about the usage of an AI service.

Which data leaves your server depends on the AI provider you choose. The provider receives the content a feature processes: for the question generators the learning text, for Essay Grading the answer of the person together with the model answer and the grading criteria. The Image Description Generator sends every image to the provider you choose for this feature: `Administration > External tools > AI module > Segment "AI features"`. If one side of the image is longer than 1024 pixels, OpenOlat scales the image down first. If you run a [generic AI provider](#ai_provider_generic) with a vision model on your own server, the images do not leave your infrastructure.

!!! warning "Attention"

    The segment "AI providers" points out that the AI functionality is a beta feature. Using it may result in unexpected behaviour.

The following actions are available for each configured AI provider:

* **Switch "Enable"**: The provider can be temporarily disabled and enabled again. The configuration is retained.
* **Button "Check API key"**: OpenOlat validates the stored key directly with the provider. On success, OpenOlat displays the number of available models; in case of an error, the provider's error message. For the generic AI provider the button is called "Check connection".
* **Button "Delete configuration"**: Removes the provider including the API key and all configurations.

![Provider Anthropic Claude with the highlighted switch Enable and the highlighted buttons Check API key and Delete configuration, so you find the actions per provider](assets/admin_external_tools_ai_provider_config_v2_en.png){ class="shadow lightbox" title="Provider Anthropic Claude in the segment AI providers · 2026.10.20" }


#### Anthropic Claude {: #ai_provider_anthropic}

If you want to use Anthropic Claude's AI models, enter your API key here. Please note that using the Anthropic Claude service may incur charges on your Anthropic account.


#### OpenAI {: #ai_provider_openai}

If you want to use OpenAI's AI models, enter your API key here. Please note that using the OpenAI module may incur charges on your OpenAI account.


#### Generic AI Provider {: #ai_provider_generic}

In the segment "AI providers" you also configure a generic OpenAI-compatible AI provider, for example vLLM, Ollama, LiteLLM or NeuralMagic. The following fields are available:<br>
**"Provider name"**: the name under which the provider is offered for selection in the AI features.<br>
**"Base URL"**: the address of the OpenAI-compatible interface, for example `https://my-server:8000/v1/`.<br>
**"API Key (optional)"**: only needed if the server requires authentication.<br>
**"Available models"**: comma-separated list of the model names on this server. OpenOlat first queries the models from the server and uses this list if the server returns none.<br>
After saving, use the button "Check connection" to test whether the server can be reached.


#### ONNX embedding model [:octicons-tag-16:{ title="from Release 21.0 (OO-9428)" }](https://track.frentix.com/issue/OO-9428){:target="_blank"} {: #onnx_embedding_model}

If Taxonomy Matching (Embeddings) is to run without an external AI provider, use an ONNX embedding model: OpenOlat loads it from a model directory on its own server, needs no API key, and no text leaves the server.<br>
As soon as a model is in the model directory, the system administration shows the section "ONNX embedding model" with the detected models under `Administration > External tools > AI module` in the segment "AI providers". There, "Rescan" detects newly placed models, and "Validate" checks whether each model loads correctly. Then, in the segment "AI features", select the provider "Local ONNX" and the embedding model for Taxonomy Matching (Embeddings), see [Module Taxonomy: Automatic assignment by AI](Modules_Taxonomy.md#ai_matching).

!!! info "frentix customers"

    The model directory and the files in it are part of the server configuration. For frentix customers, their customer advisor at frentix takes care of the change to the model directory.

[To the top of the page ^](#ai)

---

### AI features {: #ai_functions}

You configure each AI feature separately. OpenOlat loads the available models directly from the selected provider.

**You define**:

* whether to use AI (switch "Enable feature"),
* which AI provider (field "AI Provider"),
* which model should be used (field "Language model"; "Vision model" for the Image Description Generator, "Embedding model" for Taxonomy Matching),
* and whether the feature runs for persons without a choice of their own (switch "Default for users", only for "Image Description Generator" and "Essay Grading", see [Default for users](#ai_user_default)).

**AI can be integrated into the following features**:

* Taxonomy Matching (Embeddings): assignment to the matching taxonomy level via embedding model, see [Module Taxonomy: Automatic assignment by AI >](Modules_Taxonomy.md#ai_matching) [:octicons-tag-16:{ title="from Release 21.0 (OO-9428)" }](https://track.frentix.com/issue/OO-9428){:target="_blank"}
* MC Question Generator (creation of multiple-choice questions), used in [Question Bank: Create Questions >](../../manual_user/area_modules/Question_Bank_Create_Questions.md#create_with_AI) and on import into a page, see [Content Editor: Import >](../../manual_user/basic_concepts/Content_Editor/Editor_Import.md#import_ai_quiz)
* Image Description Generator (creation of image descriptions, alt texts and keywords), used in [Information and settings for items in the Media Center >](../../manual_user/basic_concepts/Media_Center_Items.md) [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9355)" }](https://track.frentix.com/issue/OO-9355){:target="_blank"}
* Essay Question Generator (creation of open-text questions with grading criteria), used in the same places as the MC Question Generator: in the question bank and on import into a page
* Essay Grading (formative AI feedback on open-text answers), used in the question bank and in the quiz of a page, see [Content Editor: Quiz and AI feedback >](../../manual_user/basic_concepts/Content_Editor/Editor_Quiz.md#ai_feedback) [:octicons-tag-16:{ title="from Release 21.0 (OO-9496)" }](https://track.frentix.com/issue/OO-9496){:target="_blank"}

The benefit of these features for authors and the places where they take effect are shown in the concept study [AI features: Application map >](../../manual_user/area_modules/AI_Features_Map.md).

![Taxonomy Matching and Image Description Generator, highlighted the switch Default for users, which decides whether the feature runs for people without a choice of their own](assets/admin_external_tools_ai_functions_v3_en.png){ class="shadow lightbox" title="Segment AI features of the AI module, top · 2026.10.20" }

Authors use the MC Question Generator in the question bank and on import into a page. They give it a source text: the text their learners work through, for example a script. OpenOlat generates multiple-choice questions with answer options from it and pre-fills a range of metadata for each question (keywords, topic and taxonomy).

For each feature except Taxonomy Matching, the "Run test" link shows an AI-generated sample. The link appears as soon as a provider and a model are selected.

The dialog "MC Question Generator Test" shows the "Input text", a fixed sample text about OpenOlat, and below it the "Generated question" with "Title", "Topic", "Keywords" and "Question" as well as the lists "Correct answers" and "Wrong answers". Below each wrong answer, the AI explains in one sentence why it is wrong.

**Example MC Question Generator:**<br>
![From the input text the AI generates title, topic, keywords, question, correct answers and wrong answers, each wrong answer with an explanation.](assets/admin_external_tools_ai_functions_MC_v2_en.png){ class="shadow lightbox" title="MC Question Generator Test dialog · 2026.12.08" }

The dialog "Image Description Generator Test" shows the "Input image", a fixed sample image, and below it the "Generated description" with "Title", "Description", "Alt text", "Subject", "Orientation", "Colors", "Categories" and "Keywords".

**Example Image Description Generator:**<br>
![From the input image the AI generates title, description, alt text, subject, orientation, colors, categories and keywords.](assets/admin_external_tools_ai_functions_image_description_v2_en.png){ class="shadow lightbox" title="Image Description Generator Test dialog · 2026.12.08" }


### Default for users [:octicons-tag-16:{ title="from Release 21.1 (OO-9784)" }](https://track.frentix.com/issue/OO-9784){:target="_blank"} {: #ai_user_default}

Two AI features work with the content of a person without the person calling them: the "Image Description Generator" describes every uploaded image, "Essay Grading" corrects free-text answers in a quiz. For these two features you use the switch "Default for users" in the segment "AI features" to define what applies to persons who have not made a choice themselves. Every person can override the default in their personal settings in the segment "AI settings", see [Personal Configuration: Settings](../../manual_user/personal_menu/Settings.md#tab_ai_settings). The other AI features are called by a person themselves, they need no default.

* **"On"**: The feature runs for everyone who has not chosen otherwise in their personal settings. For "Essay Grading", OpenOlat asks them beforehand in the dialog "AI correction", see below.
* **"Off"**: The "Image Description Generator" only runs for persons who have switched it on themselves. "Essay Grading" remains possible: the dialog "AI correction" appears here as well, and whoever agrees receives the AI feedback.

If a feature is to run for nobody, switch off "Enable feature".

![Switch Default for users for Essay Grading, highlighted directly below Enable feature](assets/admin_external_tools_ai_functions_grading_v2_en.png){ class="shadow lightbox" title="Segment AI features of the AI module, bottom · 2026.10.20" }

The switch can only be operated as long as "Enable feature" is switched on. For "Essay Grading", OpenOlat asks persons without a choice of their own at the start of a quiz in the dialog "AI correction" whether the AI may correct their answers. There the default determines which button is highlighted: "Allow once" for "On", "Not now" for "Off".

A changed default only applies to persons without a stored choice. A person stores a choice by clicking "Always allow" in the dialog "AI correction" or by selecting "On" or "Off" in the personal settings; "Allow once" and "Not now" only apply to the current quiz. You cannot set a choice for a person, but you can delete stored choices in two places. After that the default applies, and the dialog "AI correction" asks again. The two places:

* for one person in the user management in the tab "GUI preferences" of their user account, see [Manage user settings](../usermanagement/Configure_User.md),
* for all persons in the system administration under `Administration > Core configuration > GUI preferences`, with "Reset" in the row of the class `org.olat.core.commons.services.ai.AiUserPreferenceService`, see [Core configuration](Core_functions/index.md).


### Limits per feature [:octicons-tag-16:{ title="from Release 21.0.2 (OO-9677)" }](https://track.frentix.com/issue/OO-9677){:target="_blank"} {: #ai_function_limits}

For each AI feature you additionally define how much text is sent to the model, how much text the model may produce and how long OpenOlat waits for the response. The default values are also designed for reasoning models, that is, for models that think before answering.

* **"Maximum output tokens"**: limits how much text the model may produce. A reasoning model uses part of it to think before answering. If the value is too small, nothing is left for the answer and the call fails.
* **"Timeout (seconds)"**: defines how long OpenOlat waits for the response of the AI provider before the call is cancelled. Reasoning models and self-hosted models take considerably longer than other models.
* **"Maximum input characters"**: limits the length of the source text from which the AI generates questions, that is, the text authors give it as a basis. If the source text is longer, OpenOlat rejects it with an error message before it calls the AI.
* **"Maximum input words"**: limits the number of words of a free-text answer that is accepted for essay grading. OpenOlat rejects longer answers with an error message before it calls the AI. The message states the configured value.

The default values per feature:

| AI feature | Maximum input characters / input words | Maximum output tokens | Timeout (seconds) |
|---|---|---|---|
| MC Question Generator | 60000 input characters | 16384 | 180 |
| Image Description Generator | no field | 8192 | 180 |
| Essay Question Generator | 60000 input characters | 16384 | 180 |
| Essay Grading | 400 input words | 16384 | 600 |

In the question bank and on import into a page, authors generate MC and free-text questions from the same source text. If both question generators are enabled and each has an active AI provider and a language model, the smaller of their two "Maximum input characters" values applies to the source text. Therefore, increase both values together. If only one generator is set up this way, its value applies.

How far you can lower a value is defined by a lower limit per field. It states the smallest value you can enter in the field:

* "Maximum output tokens": at least 1024 tokens
* "Timeout (seconds)": at least 10 seconds
* "Maximum input characters": at least 1000 characters
* "Maximum input words": at least 50 words

OpenOlat does not accept a smaller value when saving and shows an error message at the field. You can increase any value freely.

![MC Question Generator and Essay Question Generator, each with AI provider, language model, input characters, output tokens and timeout, so you see the limits of both generators at a glance](assets/admin_external_tools_ai_functions_generators_v2_en.png){ class="shadow lightbox" title="Segment AI features of the AI module, middle · 2026.10.20" }

For a reasoning model or a self-hosted model, keep the default values or increase them. If the default is not sufficient, increase the timeout first and the output tokens afterwards.

[To the top of the page ^](#ai)

---

### AI processing pools {: #ai_pools}

In the segment "AI processing pools", you define how many AI calls are executed simultaneously per server node. The appropriate size depends on the infrastructure behind the AI provider: cloud services handle many parallel calls, a self-hosted model on a single GPU only a few.

* **Pool "Interactive" (threads)**: for AI tasks a user is actively waiting on, for example the AI correction of free-text answers.
* **Pool "Batch" (threads)**: for long-running jobs such as question generation from page content; one job can take several minutes.

By default, 8 threads are available for "Interactive" and 2 threads for "Batch". The value per pool must be between 1 and 64.

Below the two fields, the load per pool shows how many calls are currently running and how many are waiting. The "Refresh" button reloads these values.

![Highlighted load per pool with the running and waiting calls, and the highlighted button Refresh, which reloads these values](assets/admin_external_tools_ai_pools_v2_en.png){ class="shadow lightbox" title="Segment AI processing pools of the AI module · 2026.10.26" }

[To the top of the page ^](#ai)

---


### Usage log [:octicons-tag-16:{ title="from Release 21.0 (OO-9393)" }](https://track.frentix.com/issue/OO-9393){:target="_blank"} {: #ai_usage_log}

The "Usage log" records every AI call on the instance, making it traceable which AI features are used how often and how many tokens are consumed. By default, the table shows the columns "Date", "AI feature", "Duration (ms)", "Status", "Provider", "Request model" and "Total tokens". You show further columns such as "Input tokens", "Output tokens" and "Response model" via the gear icon of the table. The column "Provider" lists a generic AI provider not with its provider name, but as "Generic_" with a number.

The following are available for analysis:

* **Time range**: "This month" (preselected), "Last month", "This year", "Last year" as well as "Custom" for an own time range.
* **Filters** "AI feature" and "Status". You expand them with the arrow above the table.
* **Download** of the filtered table as an Excel file.

The "Total tokens" widget above the table shows the sum of all tokens in the selected time range.

![Highlighted widget Total tokens and the highlighted table of AI calls with date, AI feature, duration, status, provider and model, so you see the consumption of the selected time range](assets/admin_external_tools_ai_usagelog_v2_en.png){ class="shadow lightbox" title="Segment Usage log of the AI module · 2026.10.26" }

[To the top of the page ^](#ai)

---


### Preconfiguration in the server configuration [:octicons-tag-16:{ title="from Release 20.3.4 (OO-9546)" }](https://track.frentix.com/issue/OO-9546){:target="_blank"} {: #ai_properties}

!!! info "frentix customers"

    The preconfiguration is part of the server configuration and only takes effect after the next restart following a change. For frentix customers, their customer advisor at frentix takes care of the change.

If you manage your instances centrally (e.g. with Ansible or Docker images) and the same AI configuration should be preset on all of them, you preconfigure the AI module in the server configuration. You can preset:

* the AI providers OpenAI and Anthropic Claude with their API key and whether they are enabled,
* a generic AI provider with provider name, base URL, API key and available models,
* per AI feature, whether it is enabled and which AI provider and which model it uses, for the "Image Description Generator" and the "Essay Grading" also the [Default for users](#ai_user_default),
* the [Limits per feature](#ai_function_limits),
* the size of the [AI processing pools](#ai_pools),
* the Taxonomy Matching with AI provider, model and the minimum match from which OpenOlat assigns a taxonomy level, see [Module Taxonomy: Automatic assignment by AI](Modules_Taxonomy.md#ai_matching).

The following priority principle applies: The preset values act as default values. As soon as a value is saved in the AI module, the saved value permanently takes precedence. OpenOlat loads the preset values regardless of whether the provider or feature is enabled; to use them, enabling them in the AI module is all that is needed.

Without a preset, the "Default for users" is switched on for both features. An existing installation therefore behaves as before after the update, until someone changes the default or their own choice.

!!! info "Important"

    OpenOlat displays a preset generic AI provider in the segment "AI providers", but it cannot be deleted there. You create additional generic providers in the same segment.

[To the top of the page ^](#ai)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[External Tools: Overview >](External_Tools_-_Administration/index.md)<br>
[Assign roles >](../usermanagement/Assign_roles.md)<br>
[Module Taxonomy >](Modules_Taxonomy.md)<br>
[Question Bank: Create Questions >](../../manual_user/area_modules/Question_Bank_Create_Questions.md)<br>
[Content Editor: Import >](../../manual_user/basic_concepts/Content_Editor/Editor_Import.md)<br>
[Information and settings for items in the Media Center >](../../manual_user/basic_concepts/Media_Center_Items.md)<br>
[Content Editor: Quiz and AI feedback >](../../manual_user/basic_concepts/Content_Editor/Editor_Quiz.md)<br>
[AI features: Application map >](../../manual_user/area_modules/AI_Features_Map.md)<br>
[Personal Configuration: Settings >](../../manual_user/personal_menu/Settings.md)<br>
[Manage user settings >](../usermanagement/Configure_User.md)<br>
[Core configuration: Overview >](Core_functions/index.md)

**Further reading**<br>
[How do I give learners AI feedback on free-text answers in a quiz? >](../../manual_how-to/ai_essay/ai_essay.md)<br>
[Module Media Center >](Modules_Media_Center.md)

[To the top of the page ^](#ai)
