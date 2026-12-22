/*
 * Some extra JS code for the OpenOlat-docs project to extend mkdocs and the material theme. 
 * Missing pieces such as figure or lightbox support
 *
 * 15.03,2021, gnaegi@frentix.com, https://frentix.com
 */
try {	
	/* 
		Convert images to figures if they have a title element
	*/
	document.querySelectorAll("img").forEach(function(item) {
		var title = item.getAttribute('title');
		if (title && title != '' && !title.startsWith(':')) {
			const newItem = document.createElement('figure');
			newItem.innerHTML = item.outerHTML + '<figcaption>' + title + '</figcaption>';
			item.parentNode.replaceChild(newItem, item);			
		}
	});

	/* 
		Open downloads in new window
	*/
	document.querySelectorAll("a").forEach(function(item) {
		const types = ['pdf', 'odt', 'xlsx', 'docx'];
		var href = item.getAttribute('href');		
		if (href && href != '' && (href.lastIndexOf('.') > 0)) {
			type = href.substring(href.lastIndexOf('.') + 1);
			if (types.includes(type)) {
				item.setAttribute('target','_blank');			
			}			
		}
	});
	
	/* 
		Initialize the lighbox on ever image with the marker css class "lightbox" 
	*/
	document.querySelectorAll("img.lightbox").forEach(function(item) {
		item.addEventListener("click", function(event) {
			/* Class oo-lightbox (extra.css): limited in width only, a screenshot taller than
			   the window keeps its readable width and scrolls. Escape closes the lightbox. */
			var onKey = function(e) {
				if (e.key === "Escape") instance.close();
			};
			var instance = basicLightbox.create('<img src="' + event.target.src + '">', {
				className: "oo-lightbox",
				onShow: function() { document.addEventListener("keydown", onKey); },
				onClose: function() { document.removeEventListener("keydown", onKey); }
			});
			/* SVG graphics stay sharp at any size, but would open at the width written in
			   the file: stretch them to the window (08.12.2026) */
			if (/\.svg([?#]|$)/i.test(event.target.src)) {
				instance.element().querySelector("img").style.width = "95vw";
			}
			/* Screenshots of the old capture rule are stored at exactly 1150 px and would stay
			   small in the lightbox: stretch them to the window, at most 1400 px (21.10.2026) */
			else if (event.target.naturalWidth === 1150) {
				instance.element().querySelector("img").style.width = "min(95vw, 1400px)";
			}
			/* Small screenshots under 400 px would open at the size they already have on the
			   page: show them at twice their page width (larger, not sharper). Crops taken at
			   double pixel density already open at twice their page width and stay as they are
			   (14.11.2026) */
			else if (event.target.naturalWidth < 400 && event.target.clientWidth * 2 > event.target.naturalWidth) {
				instance.element().querySelector("img").style.width = (event.target.clientWidth * 2) + "px";
			}
			instance.show();
		});
	});


	/*
		Videos (hooks/oo_video.py): the picture is a link to YouTube. A click loads the
		player at the same place instead; before the click nothing is requested from
		Google. Without JavaScript the link opens YouTube.
	*/
	document.querySelectorAll("a[data-yt]").forEach(function(link) {
		link.addEventListener("click", function(event) {
			if (event.metaKey || event.ctrlKey || event.shiftKey) return;
			event.preventDefault();
			var box = document.createElement("span");
			box.className = "oo-video";
			var frame = document.createElement("iframe");
			frame.src = "https://www.youtube-nocookie.com/embed/" + link.getAttribute("data-yt") + "?autoplay=1";
			frame.title = link.getAttribute("aria-label");
			frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
			frame.allowFullscreen = true;
			frame.referrerPolicy = "strict-origin-when-cross-origin";
			box.appendChild(frame);
			link.parentNode.replaceChild(box, link);
			frame.focus();
		});
	});

	/*
		Start page: the "Ask Sophia" button submits the same field under the name
		the Sophia widget reads. Material's bundle opens its search overlay on
		?q=, sophia.js opens the chat on ?sophia=. One field, two names.
		Without JavaScript the second button degrades to a normal search.
	*/
	document.querySelectorAll("form [data-oo-ask-sophia]").forEach(function(btn) {
		var form = btn.form;
		if (!form) return;
		/* When Material's search has been moved into the page (see below), the
		   reader types into that field, not into the fallback one. Carry the
		   text over before the form is submitted. */
		function carryText(form) {
			var live = document.querySelector(".oo-home-searchslot .md-search__input");
			var field = form.querySelector("input[name='q'], input[name='sophia']");
			if (live && field) field.value = live.value;
			return field;
		}
		/* No question typed: an empty ?sophia= deep link is ignored by the widget,
		   so open the chat directly instead of submitting the form. The widget
		   renders its launcher inside the shadow root of #fxk-sophia; on pages
		   with the header search it also injects .fxk-ask-btn. */
		function openSophia() {
			var host = document.getElementById("fxk-sophia");
			var launch = host && host.shadowRoot && host.shadowRoot.querySelector("button.launch");
			var opener = (launch && !launch.hidden) ? launch : document.querySelector(".fxk-ask-btn");
			if (!opener) return false;
			opener.click();
			return true;
		}
		btn.addEventListener("click", function(event) {
			var field = carryText(form);
			if (field && field.value.trim()) {
				field.name = "sophia";
				return;
			}
			event.preventDefault();
			if (!openSophia() && field) field.focus();
		});
		form.querySelectorAll("button[type='submit']:not([data-oo-ask-sophia])").forEach(function(other) {
			other.addEventListener("click", function() {
				var field = carryText(form);
				if (field) field.name = "q";
			});
		});
	});

	/*
		Start page: the results belong under the big field, not under the header.

		Material resolves its search elements by selector when it mounts, on
		DOMContentLoaded. This file runs earlier, while the document is still
		parsing, so moving .md-search into the page here is invisible to
		Material: it finds the element wherever it sits and binds to it as
		usual. Only the theme CSS cares about the old position, because every
		open-state rule is written as
		  [data-md-toggle=search]:checked ~ .md-header .md-search__...
		Those rules simply stop matching, which is why extra.scss carries its
		own, much smaller set for the relocated field.

		The open state is driven here rather than by the theme's checkbox, so
		the dropdown does not depend on the header markup at all. Escape and a
		click outside close it; Material's own Escape handling stays untouched.

		Without JavaScript nothing moves: the slot stays empty, the fallback
		form keeps its own field and the ?q= submit still works.
	*/
	(function() {
		var slot = document.querySelector("[data-oo-search-slot]");
		var search = document.querySelector(".md-header [data-md-component=search]");
		if (!slot || !search) return;

		slot.appendChild(search);
		document.documentElement.classList.add("oo-home-live-search");

		var form = search.querySelector(".md-search__form");
		var input = search.querySelector(".md-search__input");
		if (!form || !input) return;

		/* the magnifier of the fallback field, so both look the same */
		var icon = document.createElement("i");
		icon.className = "o_icon o_icon_search oo-home-searchslot__icon";
		icon.setAttribute("aria-hidden", "true");
		form.insertBefore(icon, form.firstChild);

		var row = slot.closest ? slot.closest(".oo-home-ask__row") : null;
		var fallback = document.querySelector(".oo-home-ask__form input[name='q']");
		if (fallback && fallback.placeholder) input.placeholder = fallback.placeholder;

		function open(state) {
			if (row) row.classList.toggle("oo-home-ask__row--open", !!state);
		}
		input.addEventListener("focus", function() { open(true); });
		input.addEventListener("input", function() { open(true); });
		document.addEventListener("keydown", function(event) {
			if (event.key === "Escape") open(false);
		});
		document.addEventListener("click", function(event) {
			if (row && !row.contains(event.target)) open(false);
		});
		/* ?q=... : Material fills and focuses the field, which opens the panel */
	})();

	/*
		Start page: the example questions come from assets/sophia-questions.json,
		the file the docs team maintains. The page ships a static set as markup,
		so a failed or missing fetch simply leaves those in place.
	*/
	/*
		The chips stay on one line: every chip that would wrap onto a second
		line is removed. The full set is kept on the box, so a resize can
		re-fit the row from scratch.
	*/
	function fitChips(box) {
		var all = box.oooChips;
		if (!all) return;
		all.forEach(function(chip) { box.appendChild(chip); });
		var first = all[0];
		if (!first) return;
		var top = first.offsetTop;
		all.forEach(function(chip) {
			if (chip.offsetTop > top) box.removeChild(chip);
		});
	}
	var chipBoxes = document.querySelectorAll("[data-oo-questions]");
	chipBoxes.forEach(function(box) {
		box.oooChips = Array.prototype.slice.call(box.querySelectorAll(".oo-home-chip"));
		fitChips(box);
	});
	if (chipBoxes.length) {
		var chipTimer = null;
		window.addEventListener("resize", function() {
			clearTimeout(chipTimer);
			chipTimer = setTimeout(function() { chipBoxes.forEach(fitChips); }, 150);
		});
	}
	chipBoxes.forEach(function(box) {
		var lang = box.getAttribute("data-oo-questions");
		var src = box.getAttribute("data-oo-questions-src");
		if (!src || !window.fetch) return;
		fetch(src).then(function(response) {
			return response.ok ? response.json() : null;
		}).then(function(data) {
			var questions = data && data[lang];
			if (!questions || !questions.length) return;
			var label = box.querySelector(".oo-home-chips__label");
			box.textContent = "";
			if (label) box.appendChild(label);
			box.oooChips = questions.map(function(question) {
				var chip = document.createElement("a");
				chip.className = "oo-home-chip";
				chip.href = "?sophia=" + encodeURIComponent(question);
				chip.textContent = question;
				return chip;
			});
			fitChips(box);
		}).catch(function() { /* keep the static questions */ });
	});

	
	
} catch(e) {
	if (console) {
		console.log(e.msg)
	}	
}