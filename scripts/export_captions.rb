# Writes one SRT file per language from a story file in _data/stories.
# Usage: ruby scripts/export_captions.rb <story> [seconds_per_slide] [out_dir]
require "yaml"
require "fileutils"

story_id = ARGV[0] or abort "usage: ruby scripts/export_captions.rb <story> [seconds_per_slide] [out_dir]"
root = File.expand_path("..", __dir__)
story = YAML.load_file(File.join(root, "_data", "stories", "#{story_id}.yml"))
captions = story.fetch("captions")
seconds = Float(ARGV[1] || story.fetch("slide_seconds"))
out_dir = File.join(root, ARGV[2] || "exports/captions")
FileUtils.mkdir_p(out_dir)

def stamp(seconds_value)
  ms = (seconds_value * 1000).round
  format("%02d:%02d:%02d,%03d", ms / 3_600_000, ms / 60_000 % 60, ms / 1000 % 60, ms % 1000)
end

captions.first.keys.each do |lang|
  cues = captions.each_with_index.map do |caption, index|
    start_at = index * seconds
    end_at = (index + 1) * seconds
    "#{index + 1}\n#{stamp(start_at)} --> #{stamp(end_at)}\n#{caption.fetch(lang)}\n"
  end
  path = File.join(out_dir, "#{story_id}.#{lang}.srt")
  File.write(path, cues.join("\n"))
  puts path
end
